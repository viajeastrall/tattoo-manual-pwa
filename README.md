# Manual Datura Lab Ink (Local)

Proyecto Flask listo para levantar un **manual profesional de tatuaje** con:
- Navegación por 16 módulos
- Glosario buscable
- Checklists interactivos (persisten en el navegador)
- Calculadora de voltaje por estilo/tipo de piel
- Modo claro/oscuro y vista de impresión

## Requisitos
- Python 3.9+ recomendado
- `pip`

## Instalación
```bash
cd tattoo_manual
python3 -m venv .venv
source .venv/bin/activate  # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Abrir: http://localhost:5000

## Estructura
```
tattoo_manual/
  app.py
  data.json
  templates/
    base.html, index.html, module.html, glossary.html, checklists.html
  static/
    css/style.css
    js/main.js
    images/
```

## Personalización
- Edita `data.json` para añadir/ajustar contenido.
- Estilos en `static/css/style.css`.
- Lógica de UI en `static/js/main.js`.

## Exportar a PDF
Usa la opción de impresión del navegador (Ctrl/Cmd+P) con “Guardar como PDF” para módulos o checklists.
