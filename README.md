# Automated Semiconductor I-V Curve Tracer

A low-cost, hardware-in-the-loop semiconductor curve tracer built with a ATmega328P Microcontroller (Elegoo Uno) and Python. This system automates DC voltage sweeps across non-linear components (such as a 1N4007 silicon rectifier diode or LED), measures high-side shunt current, logs raw datasets to CSV, and plots the characteristic I-V curve.

## Design

Because our Elegoo Uno doesn't have a true built in Digital-to-Analog Converter (DAC), this circuit uses a PWM-to-Analog low-pass filter paired with high-side current sensing:
1. PWM Voltage Sweep (Pin 9): The microcontroller steps an 8-bit PWM signal (~490 Hz) across 128 increments (0 to 254), varying the duty cycle from 0% to 100%.
2. RC Low-Pass Filter (1 kΩ + 100 µF): Smooths the 490 Hz square wave into a steady DC voltage at Node A (V_in). With a cutoff frequency of f_c = (1/2)⋅π⋅RC = 1.59Hz and time constant τ = 100 ms, switching ripple is attenuated while a 250 ms step delay ensures settling before sampling.
3. High-Side Current Sensing (220 Ω Shunt): Analog pins A0 V_in and A1 (V_diode) measure the voltage drop across a series 220Ω sense resistor using 16-sample ADC oversampling. Python calculates diode current via Ohm's Law:
I_D = (V_in - V_diode)/220Ω
4. Automated Data Logging & Plotting: A Python script (PySerial + Matplotlib) triggers the sweep over UART (115200 baud), exports measurements to iv_sweep_data.csv, and generates diode_iv_curve.png.

## Materials Used

• Microcontroller: Elegoo Uno R3 (or Arduino Uno)</br>
• Filter Resistor: 1 kΩ</br>
• Filter Capacitor: 100 μF electrolytic (negative stripe to GND)</br>
• Current-Sense Resistor: 220 Ω</br>
• Device Under Test (DUT): 1N4007 Silicon Diode (cathode / silver stripe to GND)

## Arduino Pin Connections

D9 (PWM)</br>
	-connected to first terminal of 1 kΩ resistor</br>	
	-Generates variable duty-cycle PWM sweep</br>
A0</br>
	-connecrted to Node A (junction of 1 kΩ, 100 μF +, and 220 Ω)</br>	
	-Measures filtered input voltage (V_in)</br>
A1</br>
	-connected to Node B (junction of 220 Ω and Diode Anode)</br>	
	-Measures forward voltage drop (V_diode)</br>
GND</br>
	-connected to second Capacitor terminal & Diode Cathode (silver stripe)

<p align="center"> <img width="675" height="675" src="circuit_top_labled.png?raw=true"> </p>

## Circuit Layout

<p align="center"> <img width="400" height="400" src="circuit_layout.png?raw=true"> </p>

## Results (1N4007 Silicon Diode)

Cutoff Region (0.00 V - 0.45 V): Current remains 0.00 mA below the silicon P-N junction barrier potential.</br>
	• Turn-On Knee (0.50 V - 0.60 V): Exponential conduction begins smoothly.</br>
	• Forward Conduction (0.66 V - 0.73 V): Clamps near the characteristic 0.7 V silicon forward drop up to 3.28 mA (limited by the 1220 Ω total Thevenin series resistance).</br>

<p align="center"> <img width="675" height="675" src="diode_iv_curve.png?raw=true"> </p>
