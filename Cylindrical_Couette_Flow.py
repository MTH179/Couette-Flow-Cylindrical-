import numpy as np
import matplotlib.pyplot as plt

# Parameters
R1 = 1.0               # Inner cylinder radius
R2 = 3.0               # Outer cylinder radius
Omega1 = 10.0          # Inner cylinder angular velocity
Omega2 = 0.0           # Outer cylinder angular velocity (stationary)

# Coefficients A and B
A = (Omega2 * R2**2 - Omega1 * R1**2) / (R2**2 - R1**2)
B = (R1**2 * R2**2 * (Omega1 - Omega2)) / (R2**2 - R1**2)

# Radial positions
r = np.linspace(R1, R2, 500)

# Azimuthal velocity profile
u_theta = A * r + B / r

# Plotting
plt.figure(figsize=(8, 5))
plt.plot(r, u_theta, label=r'$u_\theta(r)$', color='blue', lw=2)
plt.title('Velocity Profile of Cylindrical Couette Flow', fontsize=14)
plt.xlabel('Radial Position $r$', fontsize=12)
plt.ylabel('Azimuthal Velocity $u_\\theta$', fontsize=12)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
