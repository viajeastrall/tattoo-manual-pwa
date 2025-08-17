#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script rápido para generar imágenes de tatuajes
"""

import requests
import json
import time

# Configuración
BASE_URL = "http://localhost:5000"
API_URL = f"{BASE_URL}/api/generate-image"

# Prompts de tatuajes
TATTOO_PROMPTS = [
    {
        "name": "Blackwork Geométrico",
        "prompt": "blackwork tattoo design, sacred geometry, crisp outlines, high contrast, printable stencil, vector-like, clean lines, minimalist",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature"
    },
    {
        "name": "Fine Line Floral",
        "prompt": "fine line floral tattoo, delicate linework, botanical illustration, monoline, minimal, clean stencil, elegant curves, rose flower",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature"
    },
    {
        "name": "Irezumi Dragon",
        "prompt": "japanese irezumi dragon tattoo flash, bold outlines, dynamic flow, traditional palette, ukiyo-e style, flowing composition",
        "negative": "blurry, low quality, extra fingers, deformed, artifacts, watermark, text, signature"
    }
]

def generate_tattoo_image(prompt_data):
    """Generar una imagen de tatuaje"""
    
    payload = {
        "prompt": prompt_data["prompt"],
        "negative": prompt_data["negative"],
        "steps": 4,  # Modo rápido
        "guidance": 2.0,
        "width": 512,
        "height": 512,
        "fast": True
    }
    
    try:
        print(f"🎨 Generando: {prompt_data['name']}")
        response = requests.post(API_URL, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if "url" in result:
                print(f"✅ Generado: {result['url']}")
                return result["url"]
            else:
                print(f"❌ Error: {result}")
                return None
        else:
            print(f"❌ Error HTTP {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def main():
    print("🚀 Generando imágenes de tatuajes...")
    print(f"📡 Servidor: {BASE_URL}")
    print("-" * 40)
    
    # Verificar servidor
    try:
        response = requests.get(BASE_URL, timeout=5)
        if response.status_code != 200:
            print("❌ Servidor no responde correctamente")
            return
    except:
        print("❌ No se puede conectar al servidor")
        print("💡 Asegúrate de que el servidor esté ejecutándose: python app.py")
        return
    
    print("✅ Servidor funcionando")
    print()
    
    # Generar imágenes
    for i, prompt_data in enumerate(TATTOO_PROMPTS, 1):
        print(f"\n[{i}/{len(TATTOO_PROMPTS)}] {prompt_data['name']}")
        url = generate_tattoo_image(prompt_data)
        
        if url:
            print(f"🌐 Accede a la imagen en: {BASE_URL}{url}")
        
        if i < len(TATTOO_PROMPTS):
            print("⏳ Esperando 3 segundos...")
            time.sleep(3)
    
    print("\n🎨 ¡Generación completada!")
    print("💡 Todas las imágenes están en: http://localhost:5000/static/images/generated/")

if __name__ == "__main__":
    main()

