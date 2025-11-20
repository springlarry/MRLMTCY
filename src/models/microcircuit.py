
import math
from .component import Component

class Microcircuit(Component):
    def __init__(self, name, part_number, environment, quality, temperature_c,
                 num_gates, num_pins, package_type="DIP"):
        super().__init__(name, part_number, environment, quality, temperature_c)

        self.num_gates = num_gates
        self.num_pins = num_pins
        self.package_type = package_type

    def calculate_failure_rate(self):
        # Simplified GJB/Mil-Hdbk approach for Digital ICs

        # 1. Base Failure Rate (Lambda_b)
        # Depends on Temperature and Technology (Gate count)
        # C1 (Die Complexity)
        if self.num_gates <= 100:
            c1 = 0.01
        elif self.num_gates <= 1000:
            c1 = 0.02
        else:
            c1 = 0.04

        # Temperature Factor (Pi_T)
        t_kelvin = self.temperature + 273.15
        pi_t = 0.1 * math.exp((t_kelvin - 298) * 0.05)

        # 2. Package Factor (C2 * Pi_E)
        # C2 depends on pin count and package
        c2 = 0.0001 * (self.num_pins ** 1.5)

        # Lambda_p = (C1 * Pi_T + C2 * Pi_E) * Pi_Q * Pi_L (Learning factor, assume 1)

        base_term = (c1 * pi_t) + (c2 * self.pi_e)

        self.failure_rate = base_term * self.pi_q
        return self.failure_rate
