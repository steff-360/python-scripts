# Cifrado Cesar: encriptar y desencriptar mensajes
def caesar(text: str, shift: int, decrypt: bool = False) -> str:
    shift = -shift if decrypt else shift
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

msg = "Hola Mundo Secreto"
enc = caesar(msg, 13)
dec = caesar(enc, 13, decrypt=True)
print(f"Original : {msg}")
print(f"Cifrado  : {enc}")
print(f"Descifrado: {dec}")
