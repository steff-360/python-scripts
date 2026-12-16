# Generador de contrasenas seguras con opciones configurables
import random, string

def generate_password(length=16, upper=True, lower=True, digits=True, symbols=True) -> str:
    chars = ''
    required = []
    if upper:   chars += string.ascii_uppercase;  required.append(random.choice(string.ascii_uppercase))
    if lower:   chars += string.ascii_lowercase;  required.append(random.choice(string.ascii_lowercase))
    if digits:  chars += string.digits;           required.append(random.choice(string.digits))
    if symbols: chars += '!@#$%^&*';              required.append(random.choice('!@#$%^&*'))
    remaining = [random.choice(chars) for _ in range(length - len(required))]
    password  = required + remaining
    random.shuffle(password)
    return ''.join(password)

for _ in range(3):
    print(generate_password(16))
