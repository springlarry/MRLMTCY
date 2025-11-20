
import math
from .component import Component
from .constants import get_config_param

class Resistor(Component):
    def __init__(self, name, part_number, environment, quality, temperature_c,
                 power_rated, power_operating, resistance_ohms, type_factor="RCR"):
        super().__init__(name, part_number, environment, quality, temperature_c)

        self.power_rated = power_rated
        self.power_operating = power_operating
        self.resistance = resistance_ohms
        self.type_factor = type_factor

        if self.power_rated > 0:
            self.stress = self.power_operating / self.power_rated
        else:
            self.stress = 1.0

    def calculate_failure_rate(self):
        # Load factors from config
        activation_energy_denom = get_config_param("RESISTOR_FACTORS", "BASE_TEMP_ACTIVATION_ENERGY", 50.0)
        stress_scale = get_config_param("RESISTOR_FACTORS", "STRESS_SCALE", 2.0)

        t_kelvin = self.temperature + 273.15

        # Lambda_b = 0.0005 * exp(T_factor) * exp(S_factor)
        base_rate = 0.0005 * math.exp((t_kelvin - 298) / activation_energy_denom) * math.exp(self.stress * stress_scale)

        pi_r = 1.0
        if self.resistance > 1000000:
            pi_r = 1.1
        elif self.resistance > 10000000:
            pi_r = 1.6

        self.failure_rate = base_rate * self.pi_e * self.pi_q * pi_r
        return self.failure_rate
