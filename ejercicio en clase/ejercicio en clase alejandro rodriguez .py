#correo
def validar_correo(correo):
    try:
        if "@" not in correo:
            raise ValueError("Falta el @")
        usuario, dominio = correo.split("@")
        if not usuario or "." not in dominio:
            raise ValueError("Formato inválido")
        print(f"✓ Correo válido: {correo}")
    except ValueError as e:
        print(f"✗ Error: {e}")

# Pruebas
validar_correo("usuario@correo.com")
validar_correo("invalido@")
validar_correo("sin_arroba.com")

#inventario 
inventario = {
    ("39", "negro", "tenis"): 5,
    ("40", "blanco", "casual"): 2,
    ("42", "café", "bota"): 0,
}

def verificar(talla, color, tipo):
    try:
        clave = (talla, color, tipo)
        if clave not in inventario:
            raise KeyError("Producto no existe")
        if inventario[clave] == 0:
            raise ValueError("Producto agotado")
        print(f"✓ Disponible: {inventario[clave]} pares")
    except (KeyError, ValueError) as e:
        print(f"✗ {e}")

# Pruebas
verificar("39", "negro", "tenis")
verificar("42", "café", "bota")
verificar("38", "rojo", "sandalia")

#edad 

from datetime import date, datetime

def calcular_edad(fecha_str):
    try:
        nacimiento = datetime.strptime(fecha_str, "%d/%m/%Y").date()
        if nacimiento > date.today():
            raise ValueError("La fecha no puede ser futura")
        hoy = date.today()
        edad = hoy.year - nacimiento.year - (
            (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day)
        )
        print(f"Edad: {edad} años")
    except ValueError as e:
        print(f"✗ Fecha inválida: {e}")

# Pruebas
calcular_edad("15/06/1995")
calcular_edad("20/04/2030")
calcular_edad("hoy")

#nomina

SALARIO_MINIMO = 1_300_000
AUXILIO = 162_000

def calcular_nomina(sueldo):
    try:
        sueldo = float(sueldo)
        if sueldo < SALARIO_MINIMO:
            raise ValueError(
                f"Sueldo menor al mínimo (${SALARIO_MINIMO:,.0f})"
            )
        quincena = sueldo / 2
        auxilio = AUXILIO / 2 if sueldo <= SALARIO_MINIMO * 2 else 0
        print(f"Quincena: ${quincena:,.0f} | Auxilio: ${auxilio:,.0f} | Total: ${quincena+auxilio:,.0f}")
    except ValueError as e:
        print(f"✗ {e}")

# Pruebas
calcular_nomina(1_300_000)
calcular_nomina(2_500_000)
calcular_nomina("un millón")
calcular_nomina(800_000)

#archivo

def guardar_palabras(palabras):
    try:
        if len(palabras) != 10:
            raise ValueError(
                f"Se necesitan 10 palabras, hay {len(palabras)}"
            )
        with open("palabras.txt", "w", encoding="utf-8") as f:
            for i, palabra in enumerate(palabras, 1):
                f.write(f"{i}. {palabra}\n")
        print("✓ Archivo guardado correctamente")
    except ValueError as e:
        print(f"✗ {e}")
    except OSError as e:
        print(f"✗ Error al guardar: {e}")

# Pruebas
guardar_palabras(["python", "código", "error", "lista", "función",
                  "clase", "bucle", "módulo", "archivo", "dato"])
guardar_palabras(["solo", "cinco", "palabras", "no", "bastan"])