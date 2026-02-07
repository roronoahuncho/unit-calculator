"""
Quantity class for unit-aware calculations.
"""
from src.units import get_unit, UNITS
from src.dimensions import Dimension

class Quantity:
    """A value with associated units and dimensions"""
    
    def __init__(self, value, unit_str):
        self.value = float(value)
        self.unit_str = unit_str
        self.unit = get_unit(unit_str)
        self.dimension = self.unit.dimension
    
    def to(self, target_unit_str):
        """Convert to another unit"""
        target_unit = get_unit(target_unit_str)
        
        if self.dimension != target_unit.dimension:
            raise ValueError(
                f"Cannot convert {self.unit_str} to {target_unit_str}: "
                f"incompatible dimensions"
            )
        
        # Handle temperature
        if self.unit.offset != 0 or target_unit.offset != 0:
            kelvin = (self.value + self.unit.offset) * self.unit.to_si
            result = kelvin / target_unit.to_si - target_unit.offset
        else:
            si_value = self.value * self.unit.to_si
            result = si_value / target_unit.to_si
        
        return Quantity(result, target_unit_str)
    
    def __add__(self, other):
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot add Quantity and {type(other)}")
        
        if self.dimension != other.dimension:
            raise ValueError(
                f"Cannot add quantities with different dimensions: "
                f"{self.unit_str} + {other.unit_str}"
            )
        
        other_converted = other.to(self.unit_str)
        return Quantity(self.value + other_converted.value, self.unit_str)
    
    def __sub__(self, other):
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot subtract Quantity and {type(other)}")
        
        if self.dimension != other.dimension:
            raise ValueError(
                f"Cannot subtract quantities with different dimensions"
            )
        
        other_converted = other.to(self.unit_str)
        return Quantity(self.value - other_converted.value, self.unit_str)
    
    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Quantity(self.value * other, self.unit_str)
        
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot multiply Quantity and {type(other)}")
        
        si_value = self.value * self.unit.to_si * other.value * other.unit.to_si
        result_dim = self.dimension * other.dimension
        
        result_unit = self._find_unit_for_dimension(result_dim, si_value)
        return result_unit
    
    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return Quantity(self.value / other, self.unit_str)
        
        if not isinstance(other, Quantity):
            raise TypeError(f"Cannot divide Quantity and {type(other)}")
        
        si_value = (self.value * self.unit.to_si) / (other.value * other.unit.to_si)
        result_dim = self.dimension / other.dimension
        
        result_unit = self._find_unit_for_dimension(result_dim, si_value)
        return result_unit
    
    def __rmul__(self, other):
        return self.__mul__(other)
    
    def _find_unit_for_dimension(self, dimension, si_value):
        for unit_str, unit in UNITS.items():
            if unit.dimension == dimension:
                value = si_value / unit.to_si
                return Quantity(value, unit_str)
        
        if dimension.is_dimensionless():
            return si_value
        
        return Quantity(si_value, "SI_units")
    
    def __repr__(self):
        return f"{self.value:.4g} {self.unit_str}"
    
    def __str__(self):
        return f"{self.value:.4g} {self.unit_str}"

def Force(value, unit='N'):
    return Quantity(value, unit)

def Length(value, unit='m'):
    return Quantity(value, unit)

def Pressure(value, unit='Pa'):
    return Quantity(value, unit)

def Energy(value, unit='J'):
    return Quantity(value, unit)
