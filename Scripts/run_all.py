#!/usr/bin/env python3
"""Run every testbench across PVT corners and Monte Carlo; write results/*.csv and results/summary.md.

Usage:
    export PDK_LIB=$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice
    python3 scripts/run_all.py            # corners + Monte Carlo (200 runs)
    python3 scripts/run_all.py --mc 50    # fewer Monte Carlo runs
    python3 scripts/run_all.py --no-mc
"""
import argparse, csv, math, os, random, re, shutil, statistics, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TB, BUILD, RES = (os.path.join(ROOT, d) for d in ("tb", "build", "results"))
LIB = os.environ.get("PDK_LIB") or os.path.expandvars("$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice")
CORNERS = ["tt", "ss", "ff", "sf", "fs"]
TEMPS = [-40, 27, 125]
VDD_NOM = 1.8
AVT_MV_UM = 5.0   # ASSUMED Pelgrom coefficient (mV*um) for Monte Carlo; not a foundry number
NUM = r"([-+]?\d+\.?\d*(?:[eE][-+]?\d+)?)"

def write_cfg(corner="tt", temp=27, vdd=VDD_NOM, dvt=None):
    dvt = dvt or {}
    lines = [f'.lib "{LIB}" {corner}', f".temp {temp}",
             f".param VDDV={vdd} VCM={vdd/2} CLOAD=2p"]
    lines.append(".param " + " ".join(f"DVT{i}={dvt.get(i, 0.0):.6e}" for i in (1, 2, 4, 5, 7)))
    os.makedirs(BUILD, exist_ok=True)
    open(os.path.join(BUILD, "run_cfg.inc"), "w").write("\n".join(lines) + "\n")

def ngspice(tb):
    r = subprocess.run(["ngspice", "-b", tb + ".cir"], cwd=TB, capture_output=True, text=True, timeout=300)
    return r.stdout + r.stderr

def val(out, name):
    m = re.findall(rf"^{name}\s*=\s*{NUM}", out, re.M | re.I)
    return float(m[-1]) if m else float("nan")

def run_point(corner, temp, vdd=VDD_NOM):
    write_cfg(corner, temp, vdd)
    d = {}
    o = ngspice("tb_ac")
    shutil.copy(os.path.join(RES, "bode_latest.csv"), os.path.join(RES, f"bode_{corner}_{temp}.csv"))
    d.update(gain_db=val(o, "dcgain_db"), ugb_mhz=val(o, "ugb_hz") / 1e6, pm_deg=val(o, "pm_deg"),
             gm_db=val(o, "gain_margin_db"), power_uw=val(o, "power_uw"), vos_mv=val(o, "vos_mv"))
    o = ngspice("tb_tran"); d.update(sr_vus=val(o, "sr_vus"), settle_ns=val(o, "settle_ns"))
    o = ngspice("tb_cmrr"); acm = val(o, "acm_db_lf")
    o = ngspice("tb_psrr"); asup = val(o, "asup_db_lf")
    d["cmrr_db"] = d["gain_db"] - acm
    d["psrr_db"] = d["gain_db"] - asup
    return d

def monte_carlo(n, seed=1):
    random.seed(seed)
    P = {"W1": 20, "L1": 0.5, "W3": 8, "L3": 0.5, "W5": 8, "LB": 1, "W7": 40}
    # read sizes from params.inc so the sigmas follow the design
    txt = open(os.path.join(ROOT, "netlist", "params.inc")).read()
    for k in P:
        m = re.search(rf"\b{k}=([0-9.]+)", txt)
        if m: P[k] = float(m.group(1))
    sig = lambda w, l: AVT_MV_UM / math.sqrt(w * l) * 1e-3
    s = {1: sig(P["W1"], P["L1"]), 2: sig(P["W1"], P["L1"]), 4: sig(P["W3"], P["L3"]),
         5: sig(P["W5"], P["LB"]), 7: sig(P["W7"], P["LB"])}
    rows = []
    for i in range(n):
        write_cfg("tt", 27, dvt={k: random.gauss(0, v) for k, v in s.items()})
        o = ngspice("tb_ac")
        rows.append(dict(vos_mv=val(o, "vos_mv"), gain_db=val(o, "dcgain_db"),
                         ugb_mhz=val(o, "ugb_hz") / 1e6, pm_deg=val(o, "pm_deg"), power_uw=val(o, "power_uw")))
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--mc", type=int, default=200); ap.add_argument("--no-mc", action="store_true")
    a = ap.parse_args()
    if not os.path.exists(LIB) and not os.path.expandvars(LIB).startswith("$"):
        sys.exit(f"PDK library not found: {LIB}\nSet PDK_LIB to your sky130.lib.spice path.")
    os.makedirs(RES, exist_ok=True)
    cols = ["corner", "temp_c", "gain_db", "ugb_mhz", "pm_deg", "gm_db", "sr_vus", "settle_ns", "cmrr_db", "psrr_db", "power_uw", "vos_mv"]
    rows = []
    for c in CORNERS:
        for t in TEMPS:
            d = run_point(c, t); d.update(corner=c, temp_c=t); rows.append(d)
            print(f"{c} {t:>4}C  gain {d['gain_db']:.1f} dB  UGB {d['ugb_mhz']:.1f} MHz  PM {d['pm_deg']:.1f}  SR {d['sr_vus']:.1f} V/us  P {d['power_uw']:.0f} uW", flush=True)
    with open(os.path.join(RES, "corners.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols); w.writeheader(); [w.writerow({k: (round(r[k], 3) if isinstance(r[k], float) else r[k]) for k in cols}) for r in rows]
    md = ["# Results summary", "", "## PVT corners (VDD = 1.8 V, CL = 2 pF)", "",
          "| Corner | T (C) | Gain (dB) | UGB (MHz) | PM (deg) | GM (dB) | SR (V/us) | CMRR (dB) | PSRR (dB) | Power (uW) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['corner']} | {r['temp_c']} | {r['gain_db']:.1f} | {r['ugb_mhz']:.1f} | {r['pm_deg']:.1f} | {r['gm_db']:.1f} | {r['sr_vus']:.1f} | {r['cmrr_db']:.1f} | {r['psrr_db']:.1f} | {r['power_uw']:.0f} |")
    for k, lab in [("gain_db", "Gain"), ("ugb_mhz", "UGB"), ("pm_deg", "PM"), ("power_uw", "Power")]:
        v = [r[k] for r in rows]; md.append(f"\n- Worst-case {lab}: min {min(v):.1f}, max {max(v):.1f}")
    if not a.no_mc:
        mc = monte_carlo(a.mc)
        with open(os.path.join(RES, "montecarlo.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, list(mc[0])); w.writeheader(); w.writerows(mc)
        md += ["", f"## Monte Carlo mismatch ({a.mc} runs, TT 27 C)", "",
               f"Assumed Pelgrom A_VT = {AVT_MV_UM} mV*um (not foundry data); gate-offset sources on M1, M2, M4, M5, M7.", "",
               "| Metric | Mean | Std dev | Min | Max |", "|---|---|---|---|---|"]
        for k, lab in [("vos_mv", "Input offset (mV)"), ("gain_db", "Gain (dB)"), ("ugb_mhz", "UGB (MHz)"), ("pm_deg", "PM (deg)"), ("power_uw", "Power (uW)")]:
            v = [r[k] for r in mc if not math.isnan(r[k])]
            md.append(f"| {lab} | {statistics.mean(v):.2f} | {statistics.pstdev(v):.2f} | {min(v):.2f} | {max(v):.2f} |")
    open(os.path.join(RES, "summary.md"), "w").write("\n".join(md) + "\n")
    print("\nWrote results/summary.md, corners.csv" + ("" if a.no_mc else ", montecarlo.csv"))

if __name__ == "__main__":
    main()
