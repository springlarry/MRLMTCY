
from abc import ABC, abstractmethod
from .constants import ENV_FACTORS, QUALITY_FACTORS

class Component(ABC):
    def __init__(self, name, part_number, environment, quality, temperature_c):
        """
        Base class for all components.

        :param name: Reference designator (e.g., R1, C1)
        :param part_number: Manufacturer part number
        :param environment: Environment code (e.g., "GB", "GF")
        :param quality: Quality level (e.g., "JAN", "COMMERCIAL")
        :param temperature_c: Ambient temperature in Celsius
        """
        self.name = name
        self.part_number = part_number
        self.environment = environment
        self.quality = quality
        self.temperature = temperature_c

        self.pi_e = ENV_FACTORS.get(environment, 1.0)
        self.pi_q = QUALITY_FACTORS.get(quality, 10.0)

        self.failure_rate = 0.0

    @abstractmethod
    def calculate_failure_rate(self):
        """
        Calculate the failure rate (lambda) for the component.
        Result should be stored in self.failure_rate
        Unit: Failures/10^6 hours
        """
        pass

    def get_details(self):
        return {
            "RefDes": self.name,
            "PartNumber": self.part_number,
            "Type": self.__class__.__name__,
            "Environment": self.environment,
            "Quality": self.quality,
            "Temperature": self.temperature,
            "Pi_E": self.pi_e,
            "Pi_Q": self.pi_q,
            "FailureRate": self.failure_rate
        }
