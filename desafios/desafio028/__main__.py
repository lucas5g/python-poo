from termostato import Termostato
t = Termostato()

try:
    t.temperatura = 25.3
    print(t.ftemperatura)
except Exception as e:
    print(f"Houve um problema: {e}")

