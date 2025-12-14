import matplotlib.pyplot as plt
import numpy as np

x_degrees = np.linspace(0, 360, 400)

y_values = np.sin(np.deg2rad(x_degrees))

plt.figure(figsize=(10, 6))
plt.plot(x_degrees, y_values, label='$y = \sin(x)$', color='blue')

plt.title('Graph of $y = \sin(x)$')
plt.xlabel('Angle (degrees)')
plt.ylabel('Value')

plt.xticks(np.arange(0, 361, 45))
plt.xlim(0, 360)
plt.grid(True, linestyle='--', alpha=0.7)

plt.axhline(0, color='black', linewidth=1)

plt.legend()
plt.show()