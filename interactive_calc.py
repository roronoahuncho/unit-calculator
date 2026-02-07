import sys
sys.path.insert(0, '.')

from src.quantity import Quantity
from src.units import UNITS

print("=" * 60)
print("Unit-Aware Engineering Calculator - Interactive Mode")
print("=" * 60)

# Organize units by category
UNIT_CATEGORIES = {
    'Length': ['m', 'cm', 'mm', 'km', 'in', 'ft', 'yd', 'mi'],
    'Mass': ['kg', 'g', 'mg', 'lb', 'oz', 'ton'],
    'Time': ['s', 'min', 'hr', 'day'],
    'Temperature': ['K', 'C', 'F'],
    'Area': ['m2', 'cm2', 'mm2', 'ft2', 'in2'],
    'Volume': ['m3', 'L', 'mL', 'gal', 'ft3'],
    'Velocity': ['m/s', 'km/h', 'mph', 'ft/s'],
    'Force': ['N', 'kN', 'lbf', 'kgf'],
    'Pressure': ['Pa', 'kPa', 'MPa', 'bar', 'psi', 'atm', 'mmHg'],
    'Energy': ['J', 'kJ', 'MJ', 'cal', 'kcal', 'BTU', 'kWh'],
    'Power': ['W', 'kW', 'MW', 'hp', 'BTU/hr']
}

def show_numbered_list(items, title):
    """Display numbered list and get user choice"""
    print(f"\n{title}")
    print("-" * 40)
    for i, item in enumerate(items, 1):
        print(f"{i}. {item}")
    
    while True:
        try:
            choice = int(input(f"\nSelect (1-{len(items)}): "))
            if 1 <= choice <= len(items):
                return items[choice - 1]
            print(f"Please enter a number between 1 and {len(items)}")
        except ValueError:
            print("Please enter a valid number")

while True:
    print("\n" + "=" * 60)
    print("MAIN MENU")
    print("=" * 60)
    print("1. Unit Conversion")
    print("2. Force × Distance = Work")
    print("3. Pressure × Area = Force")
    print("4. Exit")
    
    choice = input("\nChoice (1-4): ").strip()
    
    if choice == "1":
        print("\n" + "=" * 60)
        print("UNIT CONVERSION")
        print("=" * 60)
        
        # Select category
        categories = sorted(UNIT_CATEGORIES.keys())
        selected_category = show_numbered_list(categories, "SELECT DIMENSION TYPE")
        
        # Get units for selected dimension
        available_units = UNIT_CATEGORIES[selected_category]
        
        # Select FROM unit
        from_unit = show_numbered_list(available_units, f"FROM UNIT ({selected_category})")
        
        # Get value
        while True:
            try:
                value = float(input(f"\nEnter value in {from_unit}: "))
                break
            except ValueError:
                print("Please enter a valid number")
        
        # Select TO unit (same dimension only)
        to_unit = show_numbered_list(available_units, f"TO UNIT ({selected_category})")
        
        # Convert
        try:
            quantity = Quantity(value, from_unit)
            result = quantity.to(to_unit)
            print("\n" + "=" * 60)
            print("RESULT")
            print("=" * 60)
            print(f"{quantity} = {result}")
            print("=" * 60)
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    elif choice == "2":
        print("\n" + "=" * 60)
        print("WORK CALCULATION (Force × Distance = Energy)")
        print("=" * 60)
        
        # Force units
        force_units = UNIT_CATEGORIES['Force']
        force_unit = show_numbered_list(force_units, "SELECT FORCE UNIT")
        
        while True:
            try:
                force_val = float(input(f"\nForce value ({force_unit}): "))
                break
            except ValueError:
                print("Please enter a valid number")
        
        # Distance units
        dist_units = UNIT_CATEGORIES['Length']
        dist_unit = show_numbered_list(dist_units, "SELECT DISTANCE UNIT")
        
        while True:
            try:
                dist_val = float(input(f"\nDistance value ({dist_unit}): "))
                break
            except ValueError:
                print("Please enter a valid number")
        
        try:
            force = Quantity(force_val, force_unit)
            distance = Quantity(dist_val, dist_unit)
            work = force * distance
            
            print("\n" + "=" * 60)
            print("RESULT")
            print("=" * 60)
            print(f"Force: {force}")
            print(f"Distance: {distance}")
            print(f"Work: {work}")
            
            # Offer conversion
            energy_units = UNIT_CATEGORIES['Energy']
            print(f"\nConvert to different unit?")
            convert = input("(y/n): ").strip().lower()
            if convert == 'y':
                target = show_numbered_list(energy_units, "SELECT ENERGY UNIT")
                print(f"\n{work} = {work.to(target)}")
            
            print("=" * 60)
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    elif choice == "3":
        print("\n" + "=" * 60)
        print("FORCE CALCULATION (Pressure × Area = Force)")
        print("=" * 60)
        
        # Pressure units
        press_units = UNIT_CATEGORIES['Pressure']
        press_unit = show_numbered_list(press_units, "SELECT PRESSURE UNIT")
        
        while True:
            try:
                press_val = float(input(f"\nPressure value ({press_unit}): "))
                break
            except ValueError:
                print("Please enter a valid number")
        
        # Area units
        area_units = UNIT_CATEGORIES['Area']
        area_unit = show_numbered_list(area_units, "SELECT AREA UNIT")
        
        while True:
            try:
                area_val = float(input(f"\nArea value ({area_unit}): "))
                break
            except ValueError:
                print("Please enter a valid number")
        
        try:
            pressure = Quantity(press_val, press_unit)
            area = Quantity(area_val, area_unit)
            force = pressure * area
            
            print("\n" + "=" * 60)
            print("RESULT")
            print("=" * 60)
            print(f"Pressure: {pressure}")
            print(f"Area: {area}")
            print(f"Force: {force}")
            
            # Offer conversion
            force_units = UNIT_CATEGORIES['Force']
            print(f"\nConvert to different unit?")
            convert = input("(y/n): ").strip().lower()
            if convert == 'y':
                target = show_numbered_list(force_units, "SELECT FORCE UNIT")
                print(f"\n{force} = {force.to(target)}")
            
            print("=" * 60)
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    elif choice == "4":
        print("\n" + "=" * 60)
        print("Thanks for using the Unit Calculator!")
        print("=" * 60)
        break
    
    else:
        print("\n✗ Invalid choice. Please enter 1, 2, 3, or 4.")

