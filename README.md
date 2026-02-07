# Unit-Aware Engineering Calculator

A Python library for engineering calculations with automatic unit conversion and dimensional validation.

## Features

- **Automatic Unit Conversion**: Convert between SI and Imperial units seamlessly
- **Dimensional Validation**: Prevents errors like adding meters + seconds
- **Operator Overloading**: Natural mathematical operations with units
- **50+ Units**: Supports length, mass, time, force, pressure, energy, power, temperature
- **Type Safety**: Catch dimensional errors at runtime

## Installation
```bash
pip install -r requirements.txt
```

## Quick Start
```python
from src.quantity import Quantity, Force, Length

# Create quantities
force = Force(100, 'N')
distance = Length(5, 'm')

# Automatic operations
work = force * distance  # = 500 J
print(work)

# Automatic conversion
force2 = Force(20, 'lbf')
total = force + force2  # Converts automatically!
```

## Prevents Real Engineering Failures

- Mars Climate Orbiter (1999): $327M loss from lbf vs N error
- Gimli Glider (1983): Fuel calculation error (kg vs lb)

This library prevents such errors through dimensional validation.

## Testing
```bash
pytest tests/ -v
```
