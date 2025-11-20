
from src.models.resistor import Resistor
from src.models.capacitor import Capacitor
from src.models.microcircuit import Microcircuit
from src.database_handler import PartDatabase

class ReliabilityCalculator:
    def __init__(self):
        self.db = PartDatabase()
        self.components = []

    def add_component_from_dict(self, data):
        """
        Creates a component object from a dictionary (e.g., from BOM row)
        and adds it to the list.
        """
        ref_des = data.get('RefDes', 'Unknown')
        part_number = data.get('PartNumber', '')
        env = data.get('Environment', 'GB')
        quality = data.get('Quality', 'COMMERCIAL')
        temp = float(data.get('Temperature', 25))

        # Try to look up specific params from DB if PartNumber exists
        db_part = self.db.get_part(part_number)

        part_type = data.get('Type')
        if not part_type and db_part:
            part_type = db_part.get('type')

        # Merge DB params with manual overrides if any (manual takes precedence if we implemented that logic,
        # but here let's assume DB provides specs, BOM provides operating conditions)

        if part_type == 'Resistor':
            # Defaults
            r_val = 1000
            p_rated = 0.25

            if db_part:
                p = db_part.get('params', {})
                r_val = p.get('resistance_ohms', r_val)
                p_rated = p.get('power_rated', p_rated)

            # Operating conditions from BOM
            p_op = float(data.get('Power_Operating', 0.0))

            comp = Resistor(ref_des, part_number, env, quality, temp,
                            power_rated=p_rated,
                            power_operating=p_op,
                            resistance_ohms=r_val)

        elif part_type == 'Capacitor':
            c_val = 1e-6
            v_rated = 50

            if db_part:
                p = db_part.get('params', {})
                c_val = p.get('capacitance_farad', c_val)
                v_rated = p.get('voltage_rated', v_rated)

            v_op = float(data.get('Voltage_Operating', 0.0))

            comp = Capacitor(ref_des, part_number, env, quality, temp,
                             voltage_rated=v_rated,
                             voltage_operating=v_op,
                             capacitance_farad=c_val)

        elif part_type == 'Microcircuit':
            gates = 100
            pins = 14

            if db_part:
                p = db_part.get('params', {})
                gates = p.get('num_gates', gates)
                pins = p.get('num_pins', pins)

            comp = Microcircuit(ref_des, part_number, env, quality, temp,
                                num_gates=gates, num_pins=pins)

        else:
            # Unknown or generic
            print(f"Warning: Unknown component type for {ref_des} ({part_number}). Skipping.")
            return

        self.components.append(comp)

    def calculate_module_reliability(self):
        total_failure_rate = 0.0
        details = []

        for comp in self.components:
            fr = comp.calculate_failure_rate()
            total_failure_rate += fr
            details.append(comp.get_details())

        return {
            "Module_Failure_Rate_FITS": total_failure_rate,
            "MTBF_Hours": 1e6 / total_failure_rate if total_failure_rate > 0 else float('inf'),
            "Component_Details": details
        }
