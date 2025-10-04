import math

# Constants
G = 6.67430e-11  # Gravitational constant (m^3 / kg / s^2)

def orbital_speed(M, r):
    """Orbital speed around a body of mass M at distance r."""
    return math.sqrt(G * M / r)

def escape_velocity(M, r):
    """Escape velocity from a body of mass M at distance r."""
    return math.sqrt(2 * G * M / r)

# Example: Earth orbiting the Sun
M_sun = 1.989e30   # kg
r_earth_sun = 1.496e11  # meters (1 AU)

v_orbit = orbital_speed(M_sun, r_earth_sun)
print(f"Earth orbital speed around Sun: {v_orbit/1000:.2f} km/s")

# Example: Escape velocity from Earth's surface
M_earth = 5.972e24   # kg
R_earth = 6.371e6    # meters

v_escape = escape_velocity(M_earth, R_earth)
print(f"Escape velocity from Earth: {v_escape/1000:.2f} km/s")
