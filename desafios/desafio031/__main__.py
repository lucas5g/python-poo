from rentagulo import Retangulo 
r = Retangulo()
print("\n")

try:
    r.base = 12
    r.altura = 7 
    r.medidas = (8, 12)

except Exception as e:
    print(f"Ocorreu um erro do tipo {type(e).__name__}: {e}")
    print(r.medidas)

