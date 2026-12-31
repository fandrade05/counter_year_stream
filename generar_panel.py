from datetime import date
from PIL import Image, ImageDraw, ImageFont

FECHA_INICIO = date(2022, 5, 15)  # Cambia esto por tu fecha (año, mes, día)
SALIDA_PNG = "panel-partner.png"


def calcular_anios(inicio: date, hoy: date | None = None) -> int:
    if hoy is None:
        hoy = date.today()

    anios = hoy.year - inicio.year
    aun_no_cumple = (hoy.month, hoy.day) < (inicio.month, inicio.day)
    if aun_no_cumple:
        anios -= 1

    return max(0, anios)


def cargar_fuente(tamano: int):
    rutas_candidatas = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ]
    for ruta in rutas_candidatas:
        try:
            return ImageFont.truetype(ruta, tamano)
        except OSError:
            continue
    return ImageFont.load_default()


def generar_imagen(texto: str, salida: str = SALIDA_PNG) -> None:
    ancho, alto = 800, 160
    color_fondo = (18, 18, 22, 255)
    color_borde = (83, 252, 24, 255)
    color_texto = (255, 255, 255, 255)

    img = Image.new("RGBA", (ancho, alto), color_fondo)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, ancho, 6], fill=color_borde)

    fuente = cargar_fuente(36)
    bbox = draw.textbbox((0, 0), texto, font=fuente)
    texto_ancho = bbox[2] - bbox[0]
    texto_alto = bbox[3] - bbox[1]

    x = (ancho - texto_ancho) // 2
    y = (alto - texto_alto) // 2

    draw.text((x, y), texto, font=fuente, fill=color_texto)
    img.save(salida, format="PNG")


if __name__ == "__main__":
    anios = calcular_anios(FECHA_INICIO)
    unidad = "año" if anios == 1 else "años"
    mensaje = f"Llevo {anios} {unidad} como partner"
    generar_imagen(mensaje)
    print(f"Generado: {SALIDA_PNG} -> {mensaje}")