
import math
from .component import Component
from .constants import get_config_param

class Capacitor(Component):
    def __init__(self, name, part_number, environment, quality, temperature_c,
                 voltage_rated, voltage_operating, capacitance_farad, type_factor="CKR"):
        super().__init__(name, part_number, environment, quality, temperature_c)

        self.voltage_rated = voltage_rated
        self.voltage_operating = voltage_operating
        self.capacitance = capacitance_farad
        self.type_factor = type_factor

        if self.voltage_rated > 0:
            self.stress = self.voltage_operating / self.voltage_rated
        else:
            self.stress = 1.0

    def calculate_failure_rate(self):
        # Load factors from config
        activation_energy_denom = get_config_param("CAPACITOR_FACTORS", "BASE_TEMP_ACTIVATION_ENERGY", 20.0)

        t_kelvin = self.temperature + 273.15

        base_rate = 0.001 * (math.pow(self.stress / 0.5, 3) + 1) * math.exp((t_kelvin - 298) / activation_energy_denom)

        cap_uf = self.capacitance * 1e6
        if cap_uf > 0:
            pi_c = math.pow(cap_uf, 0.09)
        else:
            pi_c = 1.0

        pi_sr = 1.0

        self.failure_rate = base_rate * self.pi_e * self.pi_q * pi_c * pi_sr
        return self.failure_rate
