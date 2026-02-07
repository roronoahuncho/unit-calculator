"""
Unit definitions and conversion factors.
"""
from src.dimensions import *

class Unit:
    """Represents a unit of measurement"""
    def __init__(self, name, dimension, to_si, from_si=None, offset=0):
        self.name = name
        self.dimension = dimension
        self.to_si = to_si  # Function or factor to convert to SI
        self.from_si = from_si or (lambda x: x / to_si if callable(to_si) else x / to_si)
        self.offset = offset  # For temperature conversions
    
    def __repr__(self):
        return f"Unit({self.name})"

# Length units
UNITS = {
    # Length
    'm': Unit('meter', LENGTH, 1.0),
    'cm': Unit('centimeter', LENGTH, 0.01),
    'mm': Unit('millimeter', LENGTH, 0.001),
    'km': Unit('kilometer', LENGTH, 1000.0),
    'in': Unit('inch', LENGTH, 0.0254),
    'ft': Unit('foot', LENGTH, 0.3048),
    'yd': Unit('yard', LENGTH, 0.9144),
    'mi': Unit('mile', LENGTH, 1609.34),
    
    # Mass
    'kg': Unit('kilogram', MASS, 1.0),
    'g': Unit('gram', MASS, 0.001),
    'mg': Unit('milligram', MASS, 1e-6),
    'lb': Unit('pound', MASS, 0.453592),
    'oz': Unit('ounce', MASS, 0.0283495),
    'ton': Unit('metric ton', MASS, 1000.0),
    
    # Time
    's': Unit('second', TIME, 1.0),
    'min': Unit('minute', TIME, 60.0),
    'hr': Unit('hour', TIME, 3600.0),
    'day': Unit('day', TIME, 86400.0),
    
    # Temperature (special handling for offset)
    'K': Unit('Kelvin', TEMPERATURE, 1.0),
    'C': Unit('Celsius', TEMPERATURE, 1.0, offset=273.15),
    'F': Unit('Fahrenheit', TEMPERATURE, 5/9, offset=459.67),
    
    # Area
    'm2': Unit('square meter', AREA, 1.0),
    'cm2': Unit('square centimeter', AREA, 1e-4),
    'mm2': Unit('square millimeter', AREA, 1e-6),
    'ft2': Unit('square foot', AREA, 0.092903),
    'in2': Unit('square inch', AREA, 0.00064516),
    
    # Volume
    'm3': Unit('cubic meter', VOLUME, 1.0),
    'L': Unit('liter', VOLUME, 0.001),
    'mL': Unit('milliliter', VOLUME, 1e-6),
    'gal': Unit('gallon', VOLUME, 0.00378541),
    'ft3': Unit('cubic foot', VOLUME, 0.0283168),
    
    # Velocity
    'm/s': Unit('meter per second', VELOCITY, 1.0),
    'km/h': Unit('kilometer per hour', VELOCITY, 1/3.6),
    'mph': Unit('mile per hour', VELOCITY, 0.44704),
    'ft/s': Unit('foot per second', VELOCITY, 0.3048),
    
    # Force
    'N': Unit('Newton', FORCE, 1.0),
    'kN': Unit('kilonewton', FORCE, 1000.0),
    'lbf': Unit('pound-force', FORCE, 4.44822),
    'kgf': Unit('kilogram-force', FORCE, 9.80665),
    
    # Pressure
    'Pa': Unit('Pascal', PRESSURE, 1.0),
    'kPa': Unit('kilopascal', PRESSURE, 1000.0),
    'MPa': Unit('megapascal', PRESSURE, 1e6),
    'bar': Unit('bar', PRESSURE, 1e5),
    'psi': Unit('pound per square inch', PRESSURE, 6894.76),
    'atm': Unit('atmosphere', PRESSURE, 101325.0),
    'mmHg': Unit('millimeter of mercury', PRESSURE, 133.322),
    
    # Energy
    'J': Unit('Joule', ENERGY, 1.0),
    'kJ': Unit('kilojoule', ENERGY, 1000.0),
    'MJ': Unit('megajoule', ENERGY, 1e6),
    'cal': Unit('calorie', ENERGY, 4.184),
    'kcal': Unit('kilocalorie', ENERGY, 4184.0),
    'BTU': Unit('British thermal unit', ENERGY, 1055.06),
    'kWh': Unit('kilowatt-hour', ENERGY, 3.6e6),
    
    # Power
    'W': Unit('Watt', POWER, 1.0),
    'kW': Unit('kilowatt', POWER, 1000.0),
    'MW': Unit('megawatt', POWER, 1e6),
    'hp': Unit('horsepower', POWER, 745.7),
    'BTU/hr': Unit('BTU per hour', POWER, 0.293071),
}

def get_unit(unit_str):
    """Get unit object from string"""
    if unit_str not in UNITS:
        raise ValueError(f"Unknown unit: {unit_str}")
    return UNITS[unit_str]
