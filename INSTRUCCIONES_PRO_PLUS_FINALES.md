# 🎨 Manual Datura Lab Ink PRO+ - Versión Completa

## 🚀 Inicio Rápido (3 opciones)

### Opción 1: Makefile (recomendado)
```bash
cd ~/Descargas/tattoo_manual_PWA_semantic_queue/tattoo_manual
make install-all  # Instalación completa con GPU
make run          # Ejecutar aplicación
```

### Opción 2: Script automático
```bash
cd ~/Descargas/tattoo_manual_PWA_semantic_queue/tattoo_manual
./run_gpu.sh
```

### Opción 3: Manual paso a paso
```bash
cd ~/Descargas/tattoo_manual_PWA_semantic_queue/tattoo_manual

# 1. Entorno y dependencias
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. PyTorch con CUDA 12.1 (para RTX 3070)
pip install --index-url https://download.pytorch.org/whl/cu121 torch torchvision torchaudio
pip install xformers

# 3. Configurar variables de entorno
cp .env.example .env
# Edita .env con tus credenciales

# 4. Ejecutar
python app.py
```

## 📱 URLs de Acceso

- **Manual**: http://localhost:5000
- **Generador IA**: http://localhost:5000/images
- **Conversor Stencil**: http://localhost:5000/stencil
- **Calculadoras**: http://localhost:5000/calculators
- **Exportar PDF**: http://localhost:5000/export/pdf
- **Admin**: http://localhost:5000/admin
- **Glosario**: http://localhost:5000/glosario
- **Checklists**: http://localhost:5000/checklists

## 🎯 Funcionalidades PRO+ Implementadas

### ✅ Manual Profesional (16 módulos)
- Filosofía, Historia y Ética
- Anatomía de la Piel y Dolor
- Bioseguridad Internacional
- Herramientas y Calibración
- Técnica Base
- Estilos y Técnicas (detalle profesional)
- Flujo Operativo
- Pre-cuidado y Aftercare
- Gestión de Estudio Elite
- Color y Envejecimiento
- Solución de Problemas
- Plan de Práctica
- Tiempos y Curación
- Marcas y Proveedores
- Inventario Maestro
- Stencil y Zonas Especiales

### ✅ PWA (Progressive Web App)
- **Manifest web** con iconos 192/512
- **Service Worker** para cache offline
- **Instalable** como app nativa
- **Funciona offline** en páginas cacheadas
- **Tema oscuro/claro** persistente

### ✅ Búsqueda Semántica (Sentence-Transformers)
- **Modelo all-MiniLM-L6-v2** (384-dim)
- **Búsqueda por intención** no solo texto literal
- **Modo semántica** en el sidebar
- **Top-k resultados** con puntuación
- **Enlaces directos** a módulos/secciones

### ✅ Cola de Generación de Imágenes
- **Sistema de jobs** con hilos
- **Progreso en vivo** con polling
- **Generación asíncrona** sin bloquear UI
- **Seguimiento de estado** (queued/running/done/error)
- **Botón "Generar con cola"** en IA

### ✅ Generador de Imágenes IA
- **Stable Diffusion 2.1** (calidad profesional)
- **SD Turbo** (borradores rápidos)
- **Optimizado para RTX 3070** (8GB VRAM)
- **Parámetros ajustables** (pasos, guidance, tamaño, semilla)
- **Prompts optimizados** para tatuajes

### ✅ Conversor de Stencil (OpenCV)
- **4 presets** (fine_line, traditional, bold, geometric)
- **Detección de bordes** con algoritmo Canny
- **Dilatación configurable** para grosor de líneas
- **Descarga directa** en formato PNG
- **Perfecto para imprimir** stencils

### ✅ Calculadoras Profesionales
- **Calculadora de Greywash** con proporciones exactas
- **Estimador de sesiones** por estilo/tamaño/complejidad/zona
- **Calculadora de costos** con bonificaciones
- **Diseños de práctica** organizados por categoría

### ✅ Exportación a PDF
- **PDF editorial premium** con ReportLab
- **Tabla de contenidos** automática
- **Formato profesional** con marca Datura Lab Ink
- **Descarga directa** desde la aplicación

### ✅ Editor de Contenido (Admin)
- **Edición directa** de data.json desde la UI
- **Autenticación básica** configurable
- **Backups automáticos** antes de cada cambio
- **Validación de estructura** JSON
- **Formateo automático** del código

### ✅ Herramientas Interactivas
- **Calculadora de voltaje** por estilo/tipo de piel
- **Búsqueda global** en módulos y glosario
- **Checklists persistentes** (apertura, durante, cierre, emergencias)
- **Notas rápidas** con guardado automático
- **Modo claro/oscuro** con persistencia

## 🎨 Prompts de Ejemplo para IA

### Blackwork Geométrico
```
blackwork tattoo design, sacred geometry, crisp outlines, high contrast, printable stencil, vector-like, clean lines, minimalist
```

### Fine Line Floral
```
fine line floral tattoo, delicate linework, botanical illustration, monoline, minimal, clean stencil, elegant curves, single needle style
```

### Irezumi Clásico
```
japanese irezumi dragon tattoo flash, bold outlines, dynamic flow, traditional palette, ukiyo-e style, flowing composition
```

### Lettering Blackletter
```
blackletter script tattoo, precise kerning, ornamental flourishes, symmetrical, high legibility, gothic typography, medieval style
```

### Negative Prompt Recomendado
```
blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy
```

## 🔧 Configuración Avanzada

### Variables de Entorno (.env)
```bash
# Seguridad
SECRET_KEY=tu_clave_secreta_muy_larga_y_compleja_aqui
ADMIN_USER=admin
ADMIN_PASS=tu_password_seguro

# Modelos IA
IMG_MODEL_ID=stabilityai/stable-diffusion-2-1
IMG_MODEL_FAST=stabilityai/sd-turbo

# Marca
BRAND_NAME=Datura Lab Ink
BRAND_LOGO=✦
BRAND_COLOR=#e53935

# Configuración de la aplicación
FLASK_ENV=development
FLASK_DEBUG=true
PORT=5000

# Configuración de archivos
UPLOAD_FOLDER=static/uploads
MAX_CONTENT_LENGTH=16777216

# Configuración de PDF
PDF_OUTPUT_DIR=exports
PDF_TITLE=Manual Profesional de Tatuaje - Edición Elite
PDF_AUTHOR=Datura Lab Ink

# Configuración de IA
WATERMARK_ENABLED=true
STENCIL_ENABLED=true
```

### Comandos Makefile Útiles
```bash
make help          # Ver todos los comandos disponibles
make install-all   # Instalación completa con GPU
make run           # Ejecutar aplicación
make dev           # Modo desarrollo
make pdf           # Generar PDF
make backup        # Crear backup de datos
make restore       # Restaurar último backup
make clean         # Limpiar archivos temporales
make test          # Ejecutar pruebas básicas
make check-gpu     # Verificar GPU disponible
```

### Parámetros Recomendados

#### Para Calidad Profesional
- **Pasos**: 25-30
- **Guidance**: 7.0-8.0
- **Tamaño**: 512×512
- **Turbo**: Desactivado

#### Para Borradores Rápidos
- **Pasos**: 1-4
- **Guidance**: 1.0-2.0
- **Tamaño**: 512×512
- **Turbo**: Activado

## 📁 Estructura del Proyecto PRO+

```
tattoo_manual/
├── app.py                    # Servidor Flask principal
├── image_gen.py              # Backend generador IA
├── semantic_search.py        # Búsqueda semántica
├── jobqueue.py               # Cola de generación
├── calculators.py            # Calculadoras profesionales
├── data.json                 # Contenido del manual
├── requirements.txt          # Dependencias Python
├── .env.example              # Variables de entorno (ejemplo)
├── Makefile                  # Comandos de automatización
├── static/                   # Archivos estáticos
│   ├── manifest.webmanifest  # PWA manifest
│   ├── sw.js                 # Service Worker
│   ├── offline.html          # Página offline
│   ├── css/style.css
│   ├── js/main.js
│   ├── js/imggen.js          # JavaScript generador IA
│   └── images/
│       ├── icons/            # Iconos PWA
│       │   ├── icon-192.png
│       │   └── icon-512.png
│       └── generated/        # Imágenes generadas
└── templates/                # Plantillas HTML
    ├── base.html
    ├── index.html
    ├── module.html
    ├── glossary.html
    ├── checklists.html
    ├── images.html           # Interfaz generador IA
    ├── stencil.html          # Conversor de stencil
    ├── calculators.html      # Calculadoras
    └── admin.html            # Editor de contenido
```

## 🚨 Solución de Problemas

### Error: CUDA out of memory
```bash
# Reducir tamaño de imagen a 512×512
# Activar optimizaciones de memoria
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:128
```

### Error: Modelo no encontrado
```bash
# Verificar conexión a internet
# Primera descarga puede tardar 5-10 minutos
# Los modelos se guardan en ~/.cache/huggingface/
```

### Error: Puerto 5000 ocupado
```bash
# Cambiar puerto en .env
PORT=5001
```

### Error: Dependencias faltantes
```bash
# Reinstalar entorno virtual
rm -rf .venv
make install-all
```

### Error: PWA no funciona
```bash
# Verificar HTTPS en producción
# Service Worker requiere HTTPS excepto en localhost
# Verificar manifest.webmanifest y sw.js
```

### Error: Búsqueda semántica lenta
```bash
# Primera carga descarga el modelo (~90MB)
# Usar CPU si GPU no está disponible
# Modelo se cachea automáticamente
```

## 🎯 Workflow Recomendado

### 1. Generación de Ideas
1. Ve a http://localhost:5000/images
2. Activa "Turbo" para velocidad
3. Usa prompts simples
4. Genera 5-10 variaciones
5. Selecciona las mejores

### 2. Conversión a Stencil
1. Ve a http://localhost:5000/stencil
2. Sube la imagen seleccionada
3. Elige el preset apropiado
4. Descarga el stencil
5. Imprime para usar

### 3. Planificación de Sesión
1. Ve a http://localhost:5000/calculators
2. Usa el estimador de sesión
3. Calcula costos
4. Prepara greywash con la calculadora

### 4. Búsqueda Semántica
1. Marca "Semántica" en el buscador
2. Busca por intención (ej: "ajuste de voltaje piel fina")
3. Explora resultados por similaridad
4. Navega directamente a secciones

### 5. Generación con Cola
1. En Generador IA, usa "Generar con cola (job)"
2. Observa el progreso en vivo
3. Descarga cuando esté listo
4. Reutiliza job_id para variaciones

### 6. Ejecución
1. Consulta módulos relevantes
2. Usa calculadora de voltaje
3. Aplica checklists operativos
4. Documenta en notas rápidas

### 7. Seguimiento
1. Exporta PDF si es necesario
2. Edita contenido desde admin si hay cambios
3. Crea backups regularmente
4. Usa PWA offline cuando sea necesario

## 🔒 Licencias y Uso

### Manual de Tatuaje
- **Contenido**: Uso educativo y profesional
- **Código**: Open source

### Stable Diffusion 2.1
- **Licencia**: CreativeML OpenRAIL++
- **Uso comercial**: ✅ Permitido
- **Redistribución**: ✅ Permitida con atribución

### SD Turbo
- **Licencia**: Stability AI
- **Uso comercial**: Consultar licencia específica

### OpenCV
- **Licencia**: Apache 2.0
- **Uso comercial**: ✅ Permitido

### Sentence-Transformers
- **Licencia**: Apache 2.0
- **Uso comercial**: ✅ Permitido

## 🎯 Próximos Pasos

1. **Experimenta** con todas las funcionalidades
2. **Personaliza** contenido desde el admin
3. **Optimiza** prompts para tu estilo
4. **Comparte** resultados exitosos
5. **Contribuye** con mejoras

## 📞 Soporte

- **Logs**: Consola donde ejecutas el comando
- **Debug**: Modo debug activado por defecto
- **Recarga**: Cambios se reflejan automáticamente
- **Documentación**: Archivos README y instrucciones
- **Makefile**: Comandos de ayuda con `make help`

## 🚀 Comandos Rápidos

```bash
# Inicio rápido
make quick-start

# Instalación completa
make install-all

# Ejecutar
make run

# Generar PDF
make pdf

# Verificar GPU
make check-gpu

# Crear backup
make backup
```

## 🌟 Características Destacadas PRO+

### PWA (Progressive Web App)
- **Instalable** como app nativa en móvil/desktop
- **Funciona offline** en páginas cacheadas
- **Iconos profesionales** 192/512px
- **Tema adaptativo** claro/oscuro

### Búsqueda Semántica
- **Inteligencia artificial** para búsquedas
- **Comprensión de contexto** no solo palabras
- **Resultados relevantes** por similaridad
- **Rápida y eficiente** con modelo optimizado

### Cola de Generación
- **No bloquea la interfaz** durante generación
- **Progreso en tiempo real** con polling
- **Múltiples trabajos** simultáneos
- **Gestión de errores** robusta

---

**¡Disfruta tu Manual Profesional de Tatuaje PRO+ con todas las herramientas de nivel estudio integradas! 🎨✨**

**Funcionalidades incluidas:**
- ✅ Manual completo (16 módulos)
- ✅ PWA (offline + instalable)
- ✅ Búsqueda semántica (IA)
- ✅ Cola de generación (jobs)
- ✅ Generador de imágenes IA (SD 2.1 + Turbo)
- ✅ Conversor de stencil (OpenCV)
- ✅ Calculadoras profesionales
- ✅ Exportación a PDF
- ✅ Editor de contenido (Admin)
- ✅ Herramientas interactivas
- ✅ Configuración profesional
- ✅ Automatización con Makefile

