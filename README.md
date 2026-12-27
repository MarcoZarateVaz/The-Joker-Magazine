# The Joker Magazine

La revista que te reparte las noticias como cartas. Noticias diarias en inglés fácil (B2), una carta cada vez.

**Ver en vivo:** https://marcozaratevaz.github.io/The-Joker-Magazine/

## v0.4 · Noticias diarias con IA
Todos los días a las 3:00 PM (hora de Nueva York), GitHub Actions ejecuta `scripts/noticias.py`: lee titulares reales (y párrafos de un libro clásico de dominio público), unas IAs gratuitas los reescriben en inglés B2 y el resultado se guarda en `data/news.json`. La app lo lee sola. Si una sección falla, conserva sus noticias anteriores.

**Configurarlo (una sola vez)**
1. Crea las claves gratis en [Google AI Studio](https://aistudio.google.com/apikey), [Groq](https://console.groq.com/keys) y [OpenRouter](https://openrouter.ai/keys).
2. Guárdalas en *Settings → Secrets and variables → Actions* como `GEMINI_API_KEY`, `GROQ_API_KEY` y `OPENROUTER_API_KEY`. Nunca las escribas en un archivo.
3. En la pestaña *Actions*, abre "Noticias diarias" y pulsa *Run workflow* para probarlo.

Los modelos y las fuentes de cada sección están al principio de `scripts/noticias.py`. Al subir archivos a mano, no subas `data/news.json`: lo escribe la tarea diaria.

## v0.2 · "Carnaval de medianoche"
- Telón de teatro de entrada, mástil 3D animado, carta del Joker holográfica que sigue al ratón o la inclinación del móvil.
- Fondo con palos de baraja flotando, grano de película y foco que sigue al cursor.
- Cintas de titulares cruzadas, fichas de casino, botón "Wild card", confeti y sonidos opcionales.
- PWA instalable y offline (`manifest.webmanifest`, `sw.js`, `icons/`).

## Probar en local
```
python servir.py
```
Abre http://localhost:8341

La primera versión (mockup v0.1) está en [`v0.1/`](v0.1/), con noticias de ejemplo.
