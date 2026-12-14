# Vídeos semanales (Instagram y WeChat)

Plantillas para los vídeos verticales (1080×1920, 30 fps) de cada resumen:

- `make_reel.py`: reel en español para Instagram.
- `make_reel_en.py`: reel en inglés para Instagram.
- `make_reel_zh.py`: vídeo en chino simplificado para WeChat Canales (视频号).

Cada semana se copian, se cambian los textos y tiempos de las escenas y se renderizan.

Requisitos (no se guardan en el repositorio):

- `ffmpeg`, Python con Pillow y `fonttools` + `brotli`.
- Fuentes: Bricolage Grotesque y Literata convertidas a TTF desde `node_modules/@fontsource-variable` (carpeta `fonts/`); Noto Sans/Serif CJK SC para el chino.
- Voz en off gratuita: `pip install piper-tts` y las voces de https://github.com/rhasspy/piper/releases/tag/v0.0.2
  (`voice-es-carlfm-x-low`, `voice-en-us-lessac-low` y `voice-zh-cn-huayan-x-low`).

El vídeo sale sin música: se añade en la propia app para evitar problemas de derechos.

## Gancho (desde el nº 7)

`make_reel7.py` es la plantilla actual. Reglas del gancho:

- La primera escena se ve entera desde el primer fotograma (sin fundidos) y sobre fondo ocre, para cortar el scroll.
- Empieza por un dato concreto y llamativo del estudio, con movimiento desde el segundo 0 (contador, ondas).
- La segunda escena plantea una pregunta con opciones A/B/C para invitar a comentar.
- Respuesta con un gráfico sencillo, luego el "pero ojo" (la limitación principal) y al final la llamada a seguir la cuenta.
- El texto en pantalla repite la voz: la mayoría ve los reels sin sonido.
- Contenido entre y = 250 y y ≈ 1500 para que no lo tapen los botones de Instagram.
