"""
Physical dimensions for dimensional analysis.
"""
from dataclasses import dataclass
from typing import Dict

@dataclass(frozen=True)
class Dimension:
    """Represents physical dimensions (L, M, T, etc.)"""
    length: int = 0      # L
    mass: int = 0        # M
    time: int = 0        # T
    temperature: int = 0 # Θ
    current: int = 0     # I
    amount: int = 0      # N
    luminosity: int = 0  # J
    
    def __mul__(self, other):
        """Multiply dimensions"""
        return Dimension(
            length=self.length + other.length,
            mass=self.mass + other.mass,
            time=self.time + other.time,
            temperature=self.temperature + other.temperature,
            current=self.current + other.current,
            amount=self.amount + other.amount,
            luminosity=self.luminosity + other.luminosity
        )
    
    def __truediv__(self, other):
        """Divide dimensions"""
        return Dimension(
            length=self.length - other.length,
            mass=self.mass - other.mass,
            time=self.time - other.time,
            temperature=self.temperature - other.temperature,
            current=self.current - other.current,
            amount=self.amount - other.amount,
            luminosity=self.luminosity - other.luminosity
        )
    
    def __pow__(self, power):
        """Raise dimension to a power"""
        return Dimension(
            length=self.length * power,
            mass=self.mass * power,
            time=self.time * power,
            temperature=self.temperature * power,
            current=self.current * power,
            amount=self.amount * power,
            luminosity=self.luminosity * power
        )
    
    def is_dimensionless(self):
        """Check if this is a dimensionless quantity"""
        return all([
            self.length == 0, self.mass == 0, self.time == 0,
            self.temperature == 0, self.current == 0,
            self.amount == 0, self.luminosity == 0
        ])
    
    def __str__(self):
        parts = []
        dims = [
            ('L', self.length), ('M', self.mass), ('T', self.time),
            ('Θ', self.temperature), ('I', self.current),
            ('N', self.amount), ('J', self.luminosity)
        ]
        for symbol, power in dims:
            if power == 1:
                parts.append(symbol)
            elif power != 0:
                parts.append(f"{symbol}^{power}")
        return '·'.join(parts) if parts else '1'

# Common dimensions
DIMENSIONLESS = Dimension()
LENGTH = Dimension(length=1)
MASS = Dimension(mass=1)
TIME = Dimension(time=1)
TEMPERATURE = Dimension(temperature=1)
AREA = Dimension(length=2)
VOLUME = Dimension(length=3)
VELOCITY = Dimension(length=1, time=-1)
ACCELERATION = Dimension(length=1, time=-2)
FORCE = Dimension(mass=1, length=1, time=-2)  # N = kg·m/s²
PRESSURE = Dimension(mass=1, length=-1, time=-2)  # Pa = N/m²
ENERGY = Dimension(mass=1, length=2, time=-2)  # J = N·m
POWER = Dimension(mass=1, length=2, time=-3)  # W = J/s
