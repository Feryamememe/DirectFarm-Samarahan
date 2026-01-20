# carbon_emission.py

class CarbonEmission:
    @staticmethod
    def get_co2_impact(distance):
        """
        Formula: CO2(kg) = Distance(km) x 0.27
        """
        coefficient = 0.27
        return float(distance) * coefficient