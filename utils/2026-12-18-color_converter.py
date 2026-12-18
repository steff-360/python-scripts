# Convertir colores entre HEX, RGB y HSL
def hex_to_rgb(hex_color: str) -> tuple:
    h = hex_color.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f'#{r:02X}{g:02X}{b:02X}'

def rgb_to_hsl(r: int, g: int, b: int) -> tuple:
    r_, g_, b_ = r/255, g/255, b/255
    cmax, cmin = max(r_,g_,b_), min(r_,g_,b_)
    delta = cmax - cmin
    l = (cmax + cmin) / 2
    s = 0 if delta == 0 else delta / (1 - abs(2*l - 1))
    h = 0
    if delta:
        if cmax == r_: h = 60 * (((g_-b_)/delta) % 6)
        elif cmax == g_: h = 60 * ((b_-r_)/delta + 2)
        else: h = 60 * ((r_-g_)/delta + 4)
    return round(h), round(s*100), round(l*100)

print(hex_to_rgb('#38BDF8'))      # (56, 189, 248)
print(rgb_to_hex(56, 189, 248))   # #38BDF8
print(rgb_to_hsl(56, 189, 248))   # (199, 93, 60)
