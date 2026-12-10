#!/usr/bin/env python3
"""Make Bode, step-response and Monte Carlo plots from results/*.csv (run run_all.py first)."""
import csv, glob, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")

# Bode (wrdata layout: freq, gain_db, freq, phase_deg)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)
for f in sorted(glob.glob(os.path.join(R, "bode_*_*.csv"))):
    c, t = os.path.basename(f)[5:-4].split("_")
    if c == "tt" or t == "27":
        d = np.loadtxt(f)
        a1.semilogx(d[:, 0], d[:, 1], label=f"{c} {t}C", lw=1.2)
        a2.semilogx(d[:, 0], d[:, 3], lw=1.2)
a1.axhline(0, color="k", lw=0.6); a2.axhline(-180, color="k", lw=0.6)
a1.set_ylabel("Gain (dB)"); a2.set_ylabel("Phase (deg)"); a2.set_xlabel("Frequency (Hz)")
a1.legend(fontsize=7, ncol=2); a1.grid(True, which="both", alpha=.3); a2.grid(True, which="both", alpha=.3)
a1.set_title("Open-loop response (CL = 2 pF)")
fig.tight_layout(); fig.savefig(os.path.join(R, "bode.png"), dpi=150)

# Step response
f = os.path.join(R, "step_latest.csv")
if os.path.exists(f):
    d = np.loadtxt(f); plt.figure(figsize=(7, 3.5))
    plt.plot(d[:, 0] * 1e6, d[:, 1], label="out"); plt.plot(d[:, 2] * 1e6, d[:, 3], "--", label="in")
    plt.xlim(0, 1.5); plt.xlabel("Time (us)"); plt.ylabel("Voltage (V)"); plt.title("Unity-gain step response")
    plt.legend(); plt.grid(alpha=.3); plt.tight_layout(); plt.savefig(os.path.join(R, "step.png"), dpi=150)

# Monte Carlo histograms
f = os.path.join(R, "montecarlo.csv")
if os.path.exists(f):
    rows = list(csv.DictReader(open(f)))
    fig, ax = plt.subplots(1, 3, figsize=(10, 3))
    for a, (k, lab) in zip(ax, [("vos_mv", "Offset (mV)"), ("ugb_mhz", "UGB (MHz)"), ("pm_deg", "Phase margin (deg)")]):
        a.hist([float(r[k]) for r in rows], bins=15); a.set_xlabel(lab); a.set_ylabel("runs")
    fig.suptitle("Monte Carlo mismatch"); fig.tight_layout(); fig.savefig(os.path.join(R, "montecarlo.png"), dpi=150)
# gm/Id charts (run: cd tb && ngspice -b gmid_sweep.cir)
fn, fp = os.path.join(R, "gmid_nmos.csv"), os.path.join(R, "gmid_pmos.csv")
if os.path.exists(fn) and os.path.exists(fp):
    n, p = np.loadtxt(fn), np.loadtxt(fp)
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
    ax[0].semilogx(n[:, 3] * 1e6, n[:, 1], label="NMOS L=0.5um")
    ax[0].semilogx(p[:, 3] * 1e6, p[:, 1], label="PMOS L=0.5um")
    ax[0].set_xlabel("Id / W (uA/um)"); ax[0].set_ylabel("gm / Id (1/V)"); ax[0].legend(); ax[0].grid(True, which="both", alpha=.3)
    ax[1].plot(n[:, 0], n[:, 1], label="NMOS vs Vgs"); ax[1].plot(1.8 - p[:, 0], p[:, 1], label="PMOS vs Vsg")
    ax[1].set_xlabel("|Vgs| (V)"); ax[1].set_ylabel("gm / Id (1/V)"); ax[1].legend(); ax[1].grid(alpha=.3)
    fig.tight_layout(); fig.savefig(os.path.join(R, "gmid.png"), dpi=150)
print("plots written to", R)
