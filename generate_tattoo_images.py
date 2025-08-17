#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar imágenes de tatuajes usando el generador IA
"""

import requests
import json
import time
import os
from datetime import datetime

# Configuración
BASE_URL = "http://localhost:5000"
API_URL = f"{BASE_URL}/api/generate-image"

# Prompts de tatuajes optimizados
TATTOO_PROMPTS = [
    {
        "name": "Blackwork Geométrico",
        "prompt": "blackwork tattoo design, sacred geometry, crisp outlines, high contrast, printable stencil, vector-like, clean lines, minimalist, professional tattoo flash",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, color"
    },
    {
        "name": "Fine Line Floral",
        "prompt": "fine line floral tattoo, delicate linework, botanical illustration, monoline, minimal, clean stencil, elegant curves, single needle style, rose flower",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, thick lines"
    },
    {
        "name": "Irezumi Clásico",
        "prompt": "japanese irezumi dragon tattoo flash, bold outlines, dynamic flow, traditional palette, ukiyo-e style, flowing composition, asian art",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, modern style"
    },
    {
        "name": "Lettering Blackletter",
        "prompt": "blackletter script tattoo, precise kerning, ornamental flourishes, symmetrical, high legibility, gothic typography, medieval style, calligraphy",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, modern fonts"
    },
    {
        "name": "Neo Tradicional",
        "prompt": "neo traditional tattoo design, bold colors, clean outlines, modern traditional style, vibrant palette, professional flash art, contemporary",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, black and white"
    },
    {
        "name": "Dotwork Mandala",
        "prompt": "dotwork mandala tattoo, sacred geometry, precise dots, symmetrical design, spiritual symbols, intricate patterns, meditation art",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, solid lines"
    },
    {
        "name": "Biomecánico",
        "prompt": "biomechanical tattoo design, mechanical parts, organic integration, cyberpunk style, futuristic, detailed machinery, sci-fi art",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, simple design"
    },
    {
        "name": "Acuarela Abstracta",
        "prompt": "watercolor tattoo design, abstract art, flowing colors, paint splashes, artistic style, modern tattoo, creative design",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature, multiple heads, bad anatomy, black outlines"
    }
]

def check_server():
    """Verificar que el servidor esté funcionando"""
    try:
        response = requests.get(BASE_URL, timeout=5)
        return response.status_code == 200
    except:
        return False

def generate_image(prompt_data, fast=True):
    """Generar una imagen usando la API"""
    
    payload = {
        "prompt": prompt_data["prompt"],
        "negative": prompt_data["negative"],
        "steps": 4 if fast else 25,
        "guidance": 2.0 if fast else 7.0,
        "width": 512,
        "height": 512,
        "fast": fast
    }
    
    try:
        print(f"🎨 Generando: {prompt_data['name']}")
        response = requests.post(API_URL, json=payload, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            if "url" in result:
                print(f"✅ Generado exitosamente: {result['url']}")
                return result["url"]
            else:
                print(f"❌ Error en respuesta: {result}")
                return None
        else:
            print(f"❌ Error HTTP {response.status_code}: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
        return None

def generate_all_images(fast=True):
    """Generar todas las imágenes de tatuajes"""
    
    print("🚀 Iniciando generación de imágenes de tatuajes...")
    print(f"📡 Servidor: {BASE_URL}")
    print(f"⚡ Modo: {'Rápido' if fast else 'Calidad'}")
    print("-" * 50)
    
    # Verificar servidor
    if not check_server():
        print("❌ Error: El servidor no está funcionando en localhost:5000")
        print("💡 Ejecuta: source .venv/bin/activate && python app.py")
        return
    
    print("✅ Servidor funcionando correctamente")
    print()
    
    # Crear directorio para resultados
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_dir = f"generated_tattoos_{timestamp}"
    os.makedirs(results_dir, exist_ok=True)
    
    # Generar imágenes
    generated_images = []
    
    for i, prompt_data in enumerate(TATTOO_PROMPTS, 1):
        print(f"\n[{i}/{len(TATTOO_PROMPTS)}] {prompt_data['name']}")
        print(f"Prompt: {prompt_data['prompt'][:80]}...")
        
        image_url = generate_image(prompt_data, fast)
        
        if image_url:
            # Guardar información de la imagen
            image_info = {
                "name": prompt_data["name"],
                "url": image_url,
                "prompt": prompt_data["prompt"],
                "negative": prompt_data["negative"],
                "timestamp": datetime.now().isoformat()
            }
            generated_images.append(image_info)
            
            # Guardar en archivo
            with open(f"{results_dir}/{prompt_data['name'].replace(' ', '_')}.json", "w") as f:
                json.dump(image_info, f, indent=2, ensure_ascii=False)
        
        # Pausa entre generaciones
        if i < len(TATTOO_PROMPTS):
            print("⏳ Esperando 2 segundos...")
            time.sleep(2)
    
    # Resumen final
    print("\n" + "=" * 50)
    print("🎯 RESUMEN DE GENERACIÓN")
    print("=" * 50)
    print(f"✅ Imágenes generadas: {len(generated_images)}/{len(TATTOO_PROMPTS)}")
    print(f"📁 Directorio: {results_dir}")
    
    if generated_images:
        print("\n📋 Imágenes generadas:")
        for img in generated_images:
            print(f"  • {img['name']}: {img['url']}")
        
        # Crear archivo de resumen
        summary_file = f"{results_dir}/summary.json"
        with open(summary_file, "w") as f:
            json.dump({
                "total_generated": len(generated_images),
                "total_attempted": len(TATTOO_PROMPTS),
                "timestamp": datetime.now().isoformat(),
                "images": generated_images
            }, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Resumen guardado en: {summary_file}")
    
    print("\n🎨 ¡Generación completada!")
    print("💡 Puedes acceder a las imágenes desde: http://localhost:5000/static/images/generated/")

if __name__ == "__main__":
    import sys
    
    # Argumentos de línea de comandos
    fast_mode = True
    if len(sys.argv) > 1:
        if sys.argv[1] == "--quality":
            fast_mode = False
        elif sys.argv[1] == "--help":
            print("Uso: python generate_tattoo_images.py [--quality]")
            print("  --quality: Generar en modo calidad (más lento)")
            print("  Sin argumentos: Generar en modo rápido")
            sys.exit(0)
    
    generate_all_images(fast=fast_mode)

