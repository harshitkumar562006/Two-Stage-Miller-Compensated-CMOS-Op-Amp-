
# Two-Stage Miller-Compensated CMOS Operational Amplifier

## Project Overview

This project involves the transistor-level design and simulation of a two-stage Miller-compensated CMOS operational amplifier using the **SkyWater SKY130A 130 nm PDK**.

The circuit is designed in Xschem and simulated using Ngspice. Miller compensation is used to improve amplifier frequency stability.

## Tools and Technologies

- SkyWater SKY130A 130 nm PDK
- Xschem
- Ngspice 36
- Gnuplot
- Ubuntu on WSL

## Circuit Architecture

The design consists of:

1. NMOS differential input pair (M1, M2).
2. PMOS current-mirror active load (M3, M4).
3. NMOS tail current source (M5).
4. NMOS bias-reference transistor (M8).
5. PMOS common-source second stage (M6).
6. NMOS output current sink (M7).
7. Miller compensation network (C1 and R2).

**Biasing note:** The current simulation testbenches use fixed ideal bias voltages of 0.75 V and 0.73215 V. M8 is present in the schematic but does not generate these bias voltages in the current testbenches.

## Circuit Parameters

| Parameter | Value |
|---|---:|
| Supply voltage | 1.8 V |
| Input common-mode voltage | 0.9 V |
| Compensation capacitor | 1 pF |
| Compensation resistor | 1 kΩ |
| Bias resistor (schematic) | 100 kΩ |
| Nominal temperature | 27 °C |

## Simulation Results

### DC Operating Point

| Parameter | Result |
|---|---:|
| Output voltage | 0.900053 V |
| Supply current magnitude | 165.296 µA |
| Estimated power consumption | 297.53 µW |

Power is estimated using:

\[
P = V_{DD}\times |I_{DD}|
\]

### AC Analysis

- Low-frequency gain: approximately 73.80 dB.
- Approximate direct input-to-output 0 dB crossover: 39.25 MHz.

The crossover is not a validated return-ratio unity-gain bandwidth. Phase margin has not yet been established.

![AC Gain](results/ac_gain.png)

![AC Phase](results/ac_phase.png)

### Transient and Slew-Rate Analysis

- Output voltage range: approximately 0.900000–1.000123 V.
- Positive maximum slope: approximately 9.31 V/µs.
- Negative maximum slope: approximately -9.10 V/µs.

These are preliminary numerical measurements from the transient testbench.

### CMRR and PSRR

| Parameter | Result |
|---|---:|
| Differential-mode gain | 73.79 dB |
| Common-mode gain | 21.32 dB |
| Estimated CMRR | 52.46 dB |
| Supply-to-output transfer magnitude | -3.08 dB |

These results are preliminary and depend on the current testbench configuration.

### PVT Analysis

PVT simulations were performed across five process corners (TT, FF, SS, SF, FS) at -40 °C, 27 °C, and 125 °C.

A total of 15 operating-point simulations were completed. Significant output-voltage variation was observed, indicating that the present fixed-bias implementation is not PVT robust.

Detailed results: `results/pvt_results.csv`

### Monte Carlo Exploration

Six exploratory simulations were performed using the SKY130 mismatch model section. Mismatch-model activation and statistical validity have not yet been independently verified.

Results: `results/monte_carlo_results.csv`

## Repository Structure

```text
.
├── README.md
├── .gitignore
├── schematic/
│   └── two_stage_opamp.sch
├── simulation/
│   ├── opcheck.spice
│   ├── ac_test.spice
│   ├── slew_test.spice
│   ├── cmrr_diff.spice
│   ├── cmrr_common.spice
│   ├── psrr.spice
│   └── offset_test.spice
└── results/
    ├── ac_gain.png
    ├── ac_phase.png
    ├── pvt_results.csv
    └── monte_carlo_results.csv
```

## How to Run

1. Install Ngspice and configure the SKY130A PDK.
2. Open `schematic/two_stage_opamp.sch` in Xschem.
3. Navigate to the simulation directory.
4. Run a testbench using:

```bash
ngspice opcheck.spice
```

s.
