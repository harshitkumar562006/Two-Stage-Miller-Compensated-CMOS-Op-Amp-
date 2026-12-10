# Two-Stage Miller-Compensated CMOS Op-Amp in SkyWater 130 nm

A two-stage CMOS operational amplifier designed and verified with open-source tools
(**Ngspice** + the **SkyWater Sky130 PDK**). The repo contains the netlist, testbenches, a script that
sweeps process/voltage/temperature (PVT) corners and runs a Monte Carlo mismatch analysis, and plotting scripts.

## Topology

```
              VDD
     ┌─────────┼───────────────┐
    M3 ──┬── M4 (PMOS mirror)  M6 (PMOS common-source)
     │   │    │                 │
     │   └────┼──── o1 ──┬──────┤── out ── CL
    M1        M2     Cc+Rz──────┘
  (inn)      (inp)                │
     └───tail───┘                M7 (NMOS current source)
               │
              M5 ── mirror from M8 ◄── IBIAS = 10 µA
```

- **Stage 1:** NMOS differential pair (M1/M2), PMOS current-mirror load (M3/M4), NMOS tail source (M5).
- **Stage 2:** PMOS common-source amplifier (M6) with NMOS current-source load (M7).
- **Compensation:** Miller capacitor `Cc` with nulling resistor `Rz` between the first-stage output and the op-amp output.
- **Bias:** ideal 10 µA reference into diode-connected M8, mirrored to M5 (1:2) and M7 (1:10).

## Repository layout

```
netlist/opamp.cir      op-amp subcircuit (Sky130 devices)
netlist/params.inc     transistor sizes and compensation (edit here)
tb/tb_ac.cir           gain, UGB, phase margin, gain margin, power, offset
tb/tb_cmrr.cir         common-mode gain (CMRR)
tb/tb_psrr.cir         supply gain (PSRR)
tb/tb_tran.cir         unity-gain step: slew rate, settling time
tb/gmid_sweep.cir      gm/Id and Id/W charts for NMOS/PMOS (sizing aid)
scripts/run_all.py     PVT corner sweep + Monte Carlo -> results/summary.md
scripts/plot_results.py  Bode, step, Monte Carlo and gm/Id plots
results/               reference output of one run (regenerate on your machine)
```

## Setup

1. Install Ngspice (3.x or newer) and Python 3 with `numpy` and `matplotlib`.
2. Install the Sky130 PDK (for example with `ciel`/`volare` or `open_pdks`; follow their current docs).
3. Point the scripts at the Ngspice model library:

```bash
export PDK_LIB=$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice
```

## Run

```bash
python3 scripts/run_all.py --mc 200            # 15 PVT points + 200 Monte Carlo runs (~2 min)
(cd tb && ngspice -b gmid_sweep.cir)           # optional: gm/Id data for sizing
python3 scripts/plot_results.py                # figures into results/
```

## Sizes (W/L in µm)

| Device | W | L | Role |
|---|---|---|---|
| M1, M2 | 20 | 0.5 | input pair |
| M3, M4 | 8 | 0.5 | mirror load |
| M5 | 8 | 1.0 | tail source |
| M6 | 60 | 0.5 | second-stage driver |
| M7 | 40 | 1.0 | second-stage current source |
| M8 | 4 | 1.0 | bias diode |
| Cc / Rz | 1 pF / 2 kΩ | | Miller compensation |

Operating point (TT, 27 °C): input pair at about 10 µA each (gm/Id ≈ 22), M6 at about 140 µA (gm/Id ≈ 10),
total supply current about 171 µA. `results/gmid.png` shows the gm/Id curves used to reason about these choices.

## Results (reference run, VDD = 1.8 V, CL = 2 pF)

| Metric | TT, 27 °C | Across 15 PVT points |
|---|---|---|
| DC gain | 72.4 dB | 70.6 to 73.3 dB |
| Unity-gain bandwidth | 34.7 MHz | 26.6 to 43.7 MHz |
| Phase margin | 79.2° | 75.3° to 84.0° |
| Gain margin | 27.2 dB | 24.7 to 29.9 dB |
| Slew rate | 20.4 V/µs | 19.4 to 20.9 V/µs |
| CMRR (10 Hz) | 68.0 dB | see `results/summary.md` |
| PSRR+ (10 Hz) | 59.8 dB | see `results/summary.md` |
| Power | 307 µW | 296 to 319 µW |

PVT = corners tt, ss, ff, sf, fs at −40, 27 and 125 °C. Full table: `results/summary.md`.

**Monte Carlo (100 runs, TT, 27 °C):** input offset σ ≈ 2.5 mV; UGB σ ≈ 0.8 MHz; phase margin σ ≈ 0.2°.
The Monte Carlo run adds independent random gate-voltage offsets to M1, M2, M4, M5 and M7 using a Pelgrom
model with an **assumed** A_VT of 5 mV·µm. It is not foundry mismatch data, so treat the offset spread as an estimate.

## Limitations

- Pre-layout simulation only: no parasitic extraction, layout or post-layout analysis.
- The bias current is an ideal source; there is no on-chip bias generator.
- CMRR and PSRR are measured at a single low frequency (10 Hz). CMRR at the skewed corners (sf, fs) is sensitive to the operating point.
- Reference numbers in `results/` came from one machine and one model-library version. Re-run on yours and use your own numbers.

## Possible extensions

Add the PMOS pass transistor and feedback divider to make an LDO; add a layout (Magic or KLayout) with DRC/LVS and
post-layout simulation; replace the ideal bias source with a bandgap or beta-multiplier reference.
