import numpy as np
import matplotlib.pyplot as plt

# Time axis
t = np.linspace(0, 2*np.pi, 1000)

# AC Input Signal
Vin = np.sin(t)

# Full Wave Rectified Output (absolute value of sine wave)
Vout = np.abs(Vin)

# Plotting
plt.figure(figsize=(10,6))

plt.plot(t, Vin, label="AC Input (Vin)", linestyle='--')
plt.plot(t, Vout, label="Full Wave Output (Vout)", linewidth=2)

plt.title("Full Wave Rectifier Simulation")
plt.xlabel("Time")
plt.ylabel("Voltage")
plt.legend()
plt.grid()

plt.show()
