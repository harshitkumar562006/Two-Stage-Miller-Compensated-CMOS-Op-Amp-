# Two-Stage Miller-Compensated CMOS Operational Amplifier

## Project Overview

This project implements and simulates a two-stage CMOS operational amplifier using the **SkyWater SKY130A 130 nm Process Design Kit (PDK)**.

The circuit is designed at the transistor level using Xschem and simulated using Ngspice. Miller compensation is incorporated to improve frequency stability.

## Tools and Technologies

- **PDK:** SkyWater SKY130A (130 nm)
- **Schematic Editor:** Xschem
- **Circuit Simulator:** Ngspice 36
- **Plotting:** Gnuplot
- **Environment:** Ubuntu on WSL

## Circuit Architecture

The design consists of:

1. **Differential input stage:** NMOS differential pair (M1, M2).
2. **Active load:** PMOS current-mirror load (M3, M4).
3. **Tail current source:** NMOS transistor (M5).
4. **Bias circuit:** NMOS bias reference (M8) and resistor R1.
5. **Second gain stage:** PMOS common-source transistor (M6) with NMOS current sink (M7).
6. **Miller compensation:** Capacitor C1 and series resistor R2 connected between the first-stage output and the final output.

## Transistor Sizing

| Transistor | Function | Width (µm) | Length (µm) | Fingers |
|---|---|---:|---:|---:|
| M1, M2 | NMOS differential pair | 10.2 | 1.5 | 2 |
| M3, M4 | PMOS active load | 10 | 0.5 | 2 |
| M5 | NMOS tail current source | 20 | 2 | 4 |
| M6 | PMOS second-stage transistor | 60 | 0.5 | 12 |
| M7 | NMOS output current sink | 60 | 2 | 12 |
| M8 | NMOS bias reference | 10 | 2 | 2 |

## Circuit Parameters

| Parameter | Value |
|---|---:|
| Supply voltage | 1.8 V |
| Input common-mode voltage | 0.9 V |
| Compensation capacitor (C1) | 1 pF |
| Compensation resistor (R2) | 1 kΩ |
| Bias resistor (R1) | 100 kΩ |
| Simulation temperature | 27 °C |

## Simulation Results

### 1. DC Operating Point

| Parameter | Simulated value |
|---|---:|
| Output voltage | 0.359 V |
| Supply current magnitude | 97.22 µA |
| Estimated power consumption | 175 µW |

Power consumption is estimated using:

\[
P = V_{DD}\times |I_{DD}|
\]

### 2. AC Analysis

The AC response was simulated over a frequency range of 1 Hz to 1 GHz.

The magnitude plot indicates approximately 36 dB of low-frequency gain in the latest plotted run. The gain crossover appears around the MHz range; exact unity-gain frequency and phase margin require further numerical extraction and loop-gain verification.

### 3. Transient Analysis

A small input pulse was applied to examine the output response.

| Parameter | Observed value |
|---|---:|
| Simulation duration | 20 µs |
| Minimum output voltage | 0.358951 V |
| Maximum output voltage | 0.488217 V |
| Final output voltage | 0.474387 V |
| Output voltage variation | 129.267 mV |

## Project Files

```text
two_stage_opamp/
├── two_stage_opamp.sch
├── two_stage_opamp.spice
├── transient.txt
├── ac_bode.txt
├── ac_response.txt
├── transient_plot.png
├── bode_plot.png
├── README.md
└── ...
```

## How to Run

1. Install Ngspice and the Sky130A PDK.
2. Open the schematic using Xschem.
3. Generate the SPICE netlist.
4. Run the simulation:

```bash
ngspice two_stage_opamp.spice
```

5. Run AC or transient analyses using the appropriate Ngspice commands.

## Current Limitations and Future Improvements

The present simulation is an initial transistor-level implementation. The DC output operating point is relatively close to the lower supply rail, so the design needs further bias optimization before it can be considered a validated linear operational amplifier.

Potential improvements include:

- Optimize transistor dimensions and bias currents.
- Improve output DC operating point and output swing.
- Verify DC gain and unity-gain bandwidth.
- Determine phase margin using a proper open-loop return-ratio measurement.
- Evaluate slew rate and settling time.
- Perform process, voltage and temperature (PVT) analysis.
- Perform Monte Carlo mismatch analysis.
- Explore layout, DRC and LVS using the Sky130A design flow.

## Conclusion

This project demonstrates the design and initial simulation of a two-stage CMOS operational amplifier using an open-source analog IC design environment. It provides practical experience with transistor-level circuit design, Sky130 PDK integration, AC analysis, transient analysis and Miller compensation.
