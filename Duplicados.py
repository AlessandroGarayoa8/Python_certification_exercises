# Ejercicios de Manipulación de datos simulando que hay datos duplicados

# Problema 1
# El formulario de registro se envió dos veces para algunos clientes
# ¿Cuántos clientes distintos hay de verdad?

emails = ["ana@mail.com", "luis@mail.com", "ana@mail.com", "eva@mail.com", "luis@mail.com"]
names = ['Ana', 'Luis', 'Ana']

print(set(names))           # {'Ana', 'Luis'}
print(len(set(names)))      # 2
print('Ana' in set(names))  # True


print("\n"+"="*50)

# Problema 2
# Las respuestas de una encuesta llegaron en este orden y el informe debe mantenerlo.
# ¿Sirve list(set(answers)) para quitar los repetidos?

answers = ["bueno", "bueno", "regular", "malo"]
clean = list(set(answers))
print(clean)

print("\n"+"="*50)

# Problema 3
# Esta función usa un set seen para recordar lo que ya vio y una lista result para el orden. 
# ¿Qué muestra con las lecturas de un sensor?
def deduplicate(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:                # Si no está en 'seen', lo agrega al arreglo; si está en 'seen', lo salta
            seen.add(item)
            print(seen)                     # {21} -> {21, 23} -> {21, 23, 22}
            result.append(item)
            print(result)                   # [21] -> [21, 23] -> [21, 23, 22]
    return result

print(deduplicate([21, 23, 21, 22, 23]))


print("\n"+"="*50)

# Completa deduplicate: recibe una lista y devuelve sus valores sin repetidos, conservando la primera aparición de cada uno y su orden. 
# Usa un set seen para recordar lo que ya viste y una lista result para guardar el orden. 
# Recorre items con for y añade cada valor nuevo a los dos.

def deduplicate(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

print(deduplicate(["a", "b", "a", "c", "b"]))

print("\n"+"="*50)



def normalizar_email(email):
    """Normalizar email para comparación"""
    return email.lower().strip()

emails = [
    {"id": 1, "email": "juan@example.com", "nombre": "Juan"},
    {"id": 2, "email": "JUAN@EXAMPLE.COM", "nombre": "Juan García"},  # Mayúsculas
    {"id": 3, "email": " juan@example.com ", "nombre": "Juan G."},  # Espacios
    {"id": 4, "email": "maria@example.com", "nombre": "María"},
    {"id": 5, "email": "Maria@Example.Com", "nombre": "MARIA"},  # Mayúsculas
    {"id": 6, "email": "pedro@example.com", "nombre": "Pedro"}
]

print("LIMPIEZA DE EMAILS\n")

# Detectar duplicados por email normalizado
vistos = {}
duplicados = []

for registro in emails:
    email_norm = normalizar_email(registro["email"])
    if email_norm in vistos:
        duplicados.append((vistos[email_norm], registro["id"]))
    else:
        vistos[email_norm] = registro["id"]

print(f"Duplicados encontrados: {len(duplicados)}")
for id1, id2 in duplicados:
    print(f"  ID {id1} ≈ ID {id2}")

# Eliminar duplicados (mantener el primero)
emails_limpios = []
emails_vistos = set()

for registro in emails:
    email_norm = normalizar_email(registro["email"])
    if email_norm not in emails_vistos:
        emails_limpios.append(registro)
        emails_vistos.add(email_norm)

print(f"\nResultado:")
print(f"  Originales: {len(emails)}")
print(f"  Limpios: {len(emails_limpios)}")
print(f"  Eliminados: {len(emails) - len(emails_limpios)}")

for reg in emails_limpios:
    print(f"  {reg}")
      