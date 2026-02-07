#!/usr/bin/env python3
"""Basic usage examples for the unit calculator."""

from src.quantity import Quantity, Force, Length, Pressure, Energy

print("=" * 60)
print("Unit-Aware Engineering Calculator - Demo")
print("=" * 60)

# Example 1: Force conversion
print("\n1. FORCE CONVERSION")
force_metric = Force(100, 'N')
force_imperial = Force(20, 'lbf')
print(f"   Force 1: {force_metric}")
print(f"   Force 2: {force_imperial}")
print(f"   Force 2 in N: {force_imperial.to('N')}")
total_force = force_metric + force_imperial
print(f"   Total: {total_force}")

# Example 2: Work calculation
print("\n2. WORK CALCULATION (Force × Distance)")
force = Force(50, 'N')
distance = Length(2, 'm')
work = force * distance
print(f"   Force: {force}")
print(f"   Distance: {distance}")
print(f"   Work: {work}")

# Example 3: Pressure calculation
print("\n3. PRESSURE CONVERSION")
pressure_psi = Pressure(100, 'psi')
print(f"   Pressure: {pressure_psi}")
print(f"   In kPa: {pressure_psi.to('kPa')}")
print(f"   In bar: {pressure_psi.to('bar')}")

# Example 4: Dimensional validation
print("\n4. DIMENSIONAL VALIDATION (Error Prevention)")
try:
    length = Length(5, 'm')
    time = Quantity(3, 's')
    # This will raise an error!
    invalid = length + time
except ValueError as e:
    print(f"   ✓ Error caught: {e}")

print("\n" + "=" * 60)
print("Demo complete!")
print("=" * 60)
