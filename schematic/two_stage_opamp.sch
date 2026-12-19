v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 1820 -1030 2040 -1030 {lab=#net1}
N 1940 -1030 1940 -920 {lab=#net1}
N 1940 -860 1940 -810 {lab=GND}
N 2370 -870 2370 -820 {lab=GND}
N 1650 -860 1650 -810 {lab=GND}
N 1610 -930 1610 -890 {lab=#net2}
N 1610 -930 1640 -930 {lab=#net2}
N 1640 -930 1650 -920 {lab=#net2}
N 1610 -890 1900 -890 {lab=#net2}
N 1820 -1340 1820 -1280 {lab=VDD}
N 2040 -1340 2040 -1280 {lab=VDD}
N 2380 -1330 2380 -1220 {lab=VDD}
N 1820 -1220 1820 -1090 {lab=#net3}
N 2040 -1220 2040 -1090 {lab=#net4}
N 1780 -1250 1780 -1210 {lab=#net3}
N 1780 -1210 1820 -1210 {lab=#net3}
N 2000 -1250 2000 -1210 {lab=#net3}
N 1820 -1210 2000 -1210 {lab=#net3}
N 2040 -1190 2340 -1190 {lab=#net4}
N 2370 -1090 2370 -930 {lab=out}
N 2370 -1090 2380 -1090 {lab=out}
N 2380 -1160 2380 -1090 {lab=out}
N 1900 -890 2270 -890 {lab=#net2}
N 2270 -900 2270 -890 {lab=#net2}
N 2270 -900 2330 -900 {lab=#net2}
N 1970 -1060 2000 -1060 {lab=inp}
N 2380 -1090 2510 -1090 {lab=out}
N 2240 -1190 2240 -1160 {lab=#net4}
N 2240 -1100 2240 -1060 {lab=#net5}
N 2240 -1000 2240 -980 {lab=out}
N 2240 -980 2310 -980 {lab=out}
N 2310 -1110 2310 -980 {lab=out}
N 2310 -1110 2380 -1110 {lab=out}
N 1600 -1240 1600 -1110 {lab=VDD}
N 1600 -1050 1600 -960 {lab=#net2}
N 1600 -960 1650 -960 {lab=#net2}
N 1650 -960 1650 -920 {lab=#net2}
N 1730 -1060 1780 -1060 {lab=inn}
N 1730 -1060 1730 -1030 {lab=inn}
N 1730 -970 1730 -830 {lab=GND}
N 1730 -830 1730 -810 {lab=GND}
N 1730 -810 1940 -810 {lab=GND}
N 1970 -1000 2030 -1000 {lab=inp}
N 1970 -1060 1970 -1000 {lab=inp}
N 2030 -940 2030 -810 {lab=GND}
N 1940 -810 2030 -810 {lab=GND}
N 1530 -1270 1530 -1230 {lab=VDD}
N 1530 -1270 1600 -1270 {lab=VDD}
N 1600 -1270 1600 -1240 {lab=VDD}
N 1530 -1170 1530 -1120 {lab=GND}
C {sky130_fd_pr/nfet3_01v8.sym} 1800 -1060 0 0 {name=M1
W=10.2
L=1.5
body=GND
nf=2
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet3_01v8.sym} 2020 -1060 0 0 {name=M2
W=10.2
L=1.5
body=GND
nf=2
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet3_01v8.sym} 1800 -1250 0 0 {name=M3
W=10
L=0.5
body=VDD
nf=2
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet3_01v8.sym} 2020 -1250 0 0 {name=M4
W=10
L=0.5
body=VDD
nf=2
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet3_01v8.sym} 1920 -890 0 0 {name=M5
W=20
L=2
body=GND
nf=4
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet3_01v8.sym} 1630 -890 0 0 {name=M8
W=10
L=2
body=GND
nf=2
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/pfet3_01v8.sym} 2360 -1190 0 0 {name=M6
W=60
L=0.5
body=VDD
nf=12
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_01v8
spiceprefix=X
}
C {sky130_fd_pr/nfet3_01v8.sym} 2350 -900 0 0 {name=M7
W=60
L=2
body=GND
nf=12
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_01v8
spiceprefix=X
}
C {lab_pin.sym} 1940 -810 0 0 {name=p1 sig_type=std_logic lab=GND}
C {lab_pin.sym} 2370 -820 0 0 {name=p2 sig_type=std_logic lab=GND}
C {lab_pin.sym} 1650 -810 0 0 {name=p3 sig_type=std_logic lab=GND}
C {lab_pin.sym} 1820 -1340 0 0 {name=p4 sig_type=std_logic lab=VDD}
C {lab_pin.sym} 2040 -1340 0 0 {name=p5 sig_type=std_logic lab=VDD}
C {lab_pin.sym} 2380 -1330 0 0 {name=p6 sig_type=std_logic lab=VDD}
C {lab_pin.sym} 1730 -1060 0 0 {name=p7 sig_type=std_logic lab=inn}
C {lab_pin.sym} 1970 -1060 0 0 {name=p8 sig_type=std_logic lab=inp}
C {lab_pin.sym} 2510 -1090 0 0 {name=p9 sig_type=std_logic lab=out}
C {capa.sym} 2240 -1130 0 0 {name=C1
m=1
value=1p
footprint=1206
device="ceramic capacitor"}
C {res.sym} 2240 -1030 0 0 {name=R2
value=1k
footprint=1206
device=resistor
m=1}
C {lab_pin.sym} 1600 -1240 0 0 {name=p10 sig_type=std_logic lab=VDD}
C {res.sym} 1600 -1080 0 0 {name=R1
value=100k
footprint=1206
device=resistor
m=1}
C {vsource.sym} 1730 -1000 0 0 {name=V1 value=0.9 savecurrent=false}
C {vsource.sym} 2030 -970 0 0 {name=V2 value=0.9 savecurrent=false}
C {vsource.sym} 1530 -1200 0 0 {name=V3 value=1.8 savecurrent=false}
C {lab_pin.sym} 1530 -1120 0 0 {name=p11 sig_type=std_logic lab=GND}
C {code_shown.sym} 2040 -1380 0 0 {name=s1 only_toplevel=false value=".lib /usr/local/share/pdk/sky130A/libs.tech/ngspice/sky130.lib.spice tt"}
