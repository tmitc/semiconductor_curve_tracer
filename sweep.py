__version__ = "1.0.0"
__author__ = "tmitc"
__status__ = "Production"

import time
import csv
import serial
import matplotlib.pyplot as plt

PORT = "COM3"          #Using my laptops using COM3 port but other ports should work as well
BAUD_RATE = 115200
R_SENSE = 220.0        #220 Ohm sense resistor
DEVICE_NAME = "1N4007 Silicon Diode"

ser = serial.Serial(PORT, BAUD_RATE, timeout=2)
time.sleep(2)          #Wait for Arduino auto-reset after serial connection

print(f"Starting I-V sweep for {DEVICE_NAME} (takes ~35 seconds)...")
ser.write(b"S")

voltages = []
currents_ma = []

while True:
    line = ser.readline().decode("utf-8").strip()
    if line == "DONE":
        break
    if "," in line:
        v_in_str, v_d_str = line.split(",")
        v_in = float(v_in_str)
        v_d = float(v_d_str)
        i_ma = ((v_in - v_d) / R_SENSE) * 1000.0  # Convert Amps to milliamps

        voltages.append(v_d)
        currents_ma.append(i_ma)
        print(f"V_diode = {v_d:.3f} V | I_diode = {i_ma:.2f} mA")

ser.close()

#Save raw data to CSV
with open("iv_sweep_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Diode_Voltage_V", "Diode_Current_mA"])
    writer.writerows(zip(voltages, currents_ma))

#Plot I-V Characteristic Curve
plt.figure(figsize=(8, 5))
plt.plot(voltages, currents_ma, marker="o", markersize=4, linewidth=1.8, color="#1f77b4", label=DEVICE_NAME)
plt.title(f"Measured Semiconductor I-V Characteristic Curve ({DEVICE_NAME})", fontsize=13, fontweight="bold")
plt.xlabel("Forward Voltage Drop, V_D (Volts)", fontsize=11)
plt.ylabel("Forward Current, I_D (mA)", fontsize=11)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("diode_iv_curve.png", dpi=300)
plt.show()