# Contador de Partner para Panel

Genera automáticamente una imagen `panel-partner.png` con los años transcurridos desde una fecha inicial usando Python, Pillow y GitHub Actions.

## Configuración

1. Edita `FECHA_INICIO` en `generar_panel.py`.
2. Ajusta la expresión `cron` (en UTC) en `.github/workflows/actualizar-panel.yml`.
3. Sube los archivos al repositorio y ejecuta el workflow desde la pestaña **Actions** con **Run workflow** para generar el primer `panel-partner.png`.