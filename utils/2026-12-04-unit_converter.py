# Conversor de unidades: temperatura, longitud, peso
CONVERSIONS = {
    'length': {'m': 1, 'km': 1000, 'cm': 0.01, 'mm': 0.001, 'mi': 1609.34, 'ft': 0.3048, 'in': 0.0254},
    'weight': {'kg': 1, 'g': 0.001, 'lb': 0.453592, 'oz': 0.0283495, 'mg': 1e-6},
}

def convert(value: float, from_unit: str, to_unit: str, category: str) -> float:
    table = CONVERSIONS[category]
    return value * table[from_unit] / table[to_unit]

def celsius_to_f(c): return c * 9/5 + 32
def fahrenheit_to_c(f): return (f - 32) * 5/9

print(f"5 km = {convert(5, 'km', 'm', 'length')} m")        # 5000.0
print(f"10 lb = {convert(10, 'lb', 'kg', 'weight'):.2f} kg") # 4.54
print(f"100 C = {celsius_to_f(100)} F")                       # 212.0
