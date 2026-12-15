# Tipos de valores Nulos en Python.

# None - Valor nulo nativo en Python
valor = None
print(valor is None) # True
print(type(valor))   # <class 'NoneType'>

# Comparación
if valor is None:
    print("Es None") # 'Es None'

# NaN - "Not a Number" (float especial)
import math
nan = float('nan')
print(nan)                # nan
print(math.isnan(nan))    # True
print(nan == nan)         # False (¡peculiar!)

# Comparación con math.isnan() es más confiable
if math.isnan(nan):
    print("Es NaN")

# Problemas con NaN
lista = [1, float('nan'), 3]
print(float('nan') in lista)     # False (¡porque NaN != NaN!)
print(any(math.isnan(x) if isinstance(x, float) else False for x in lista))  # True

# NULL en JSON (se convierte a None)
import json
datos = json.loads('{"nombre": "Juan", "edad": null}')
print(datos["edad"])      # None
print(datos["edad"] is None)  # True

# COMPARACIÓN DE VALORES NULOS
print("\nComparaciones:")
print(None == None)       # True
print(None is None)       # True
print(float('nan') == float('nan'))    # False (¡cuidado!)
print(float('nan') is float('nan'))    # False

# MEJORES PRÁCTICAS
def es_nulo(valor):
    """Verificar si un valor es nulo (None, NaN, cadena vacía)"""
    if valor is None:
        return True
    if isinstance(valor, float) and math.isnan(valor):
        return True
    if isinstance(valor, str) and valor.strip() == '':
        return True
    return False

print("\nVerificación de valores nulos:")
print(es_nulo(None))               # True
print(es_nulo(float('nan')))       # True
print(es_nulo(''))                 # True
print(es_nulo('  '))               # True
print(es_nulo(0))                  # False
print(es_nulo(False))              # False