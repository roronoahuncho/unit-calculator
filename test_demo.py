import sys
sys.path.insert(0, '.')

from src.quantity import Quantity, Force, Length, Pressure

print("=" * 60)
print("Unit-Aware Engineering Calculator - Demo")
print("=" * 60)

# Force conversion
print("\n1. FORCE CONVERSION")
force_metric = Force(100, 'N')
force_imperial = Force(20, 'lbf')
print(f"   Force 1: {force_metric}")
print(f"   Force 2: {force_imperial}")
print(f"   Force 2 in N: {force_imperial.to('N')}")
total = force_metric + force_imperial
print(f"   Total: {total}")

# Work calculation
print("\n2. WORK CALCULATION (Force × Distance)")
force = Force(50, 'N')
distance = Length(2, 'm')
work = force * distance
print(f"   Force: {force}")
print(f"   Distance: {distance}")
print(f"   Work: {work}")

# Pressure
print("\n3. PRESSURE CONVERSION")
pressure = Pressure(100, 'psi')
print(f"   Pressure: {pressure}")
print(f"   In kPa: {pressure.to('kPa')}")

print("\n" + "=" * 60)
