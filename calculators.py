#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadoras profesionales para tatuaje
- Calculadora de Greywash
- Estimador de sesiones
- Calculadora de costos
"""

def calculate_greywash(base_volume=10, num_cups=6):
    """
    Calcula las proporciones de greywash para diferentes copas
    
    Args:
        base_volume: Volumen base en ml (por defecto 10ml)
        num_cups: Número de copas (por defecto 6)
    
    Returns:
        Lista de diccionarios con las proporciones
    """
    
    # Proporciones estándar de greywash
    proportions = [
        {"name": "Negro puro", "ratio": "1:0", "description": "Negro de línea"},
        {"name": "GW1", "ratio": "1:1", "description": "Gris muy oscuro"},
        {"name": "GW2", "ratio": "1:3", "description": "Gris oscuro"},
        {"name": "GW3", "ratio": "1:5", "description": "Gris medio"},
        {"name": "GW4", "ratio": "1:8", "description": "Gris claro"},
        {"name": "GW5", "ratio": "1:12", "description": "Gris muy claro"},
        {"name": "GW6", "ratio": "1:20", "description": "Gris ultra claro"}
    ]
    
    results = []
    
    for i, prop in enumerate(proportions[:num_cups]):
        if i == 0:  # Negro puro
            black_ml = base_volume
            water_ml = 0
        else:
            # Extraer proporción (ej: "1:3" -> 1 y 3)
            parts = prop["ratio"].split(":")
            black_part = int(parts[0])
            water_part = int(parts[1])
            
            # Calcular volúmenes
            total_parts = black_part + water_part
            black_ml = round((base_volume * black_part) / total_parts, 1)
            water_ml = round((base_volume * water_part) / total_parts, 1)
        
        results.append({
            "name": prop["name"],
            "ratio": prop["ratio"],
            "description": prop["description"],
            "black_ml": black_ml,
            "water_ml": water_ml,
            "total_ml": round(black_ml + water_ml, 1)
        })
    
    return results

def estimate_session_time(style, size, complexity, body_area):
    """
    Estima el tiempo de sesión basado en múltiples factores
    
    Args:
        style: Estilo de tatuaje
        size: Tamaño (S/M/L/XL)
        complexity: Complejidad (1-5)
        body_area: Zona del cuerpo
    
    Returns:
        Diccionario con estimaciones
    """
    
    # Tiempos base por estilo (en horas)
    style_times = {
        "fine_line": {"base": 1.5, "multiplier": 0.8},
        "microrealismo": {"base": 2.0, "multiplier": 1.2},
        "realismo": {"base": 3.0, "multiplier": 1.5},
        "tradicional": {"base": 2.5, "multiplier": 1.0},
        "neo_tradicional": {"base": 3.0, "multiplier": 1.3},
        "blackwork": {"base": 2.0, "multiplier": 1.1},
        "blackout": {"base": 4.0, "multiplier": 1.8},
        "dotwork": {"base": 2.5, "multiplier": 1.2},
        "geometric": {"base": 2.0, "multiplier": 1.0},
        "lettering": {"base": 1.5, "multiplier": 0.9},
        "tribal": {"base": 2.5, "multiplier": 1.1},
        "japanese": {"base": 3.5, "multiplier": 1.4}
    }
    
    # Multiplicadores por tamaño
    size_multipliers = {
        "S": 0.5,   # Pequeño (5x5 cm)
        "M": 1.0,   # Mediano (10x10 cm)
        "L": 2.0,   # Grande (15x15 cm)
        "XL": 3.5   # Extra grande (20x20+ cm)
    }
    
    # Multiplicadores por complejidad
    complexity_multipliers = {
        1: 0.7,  # Muy simple
        2: 0.85, # Simple
        3: 1.0,  # Normal
        4: 1.3,  # Complejo
        5: 1.6   # Muy complejo
    }
    
    # Multiplicadores por zona del cuerpo
    area_multipliers = {
        "cara": 1.4,
        "cuello": 1.3,
        "hombro": 1.0,
        "brazo": 1.0,
        "antebrazo": 1.0,
        "mano": 1.2,
        "pecho": 1.1,
        "costilla": 1.3,
        "abdomen": 1.0,
        "espalda": 1.2,
        "pierna": 1.0,
        "pantorrilla": 1.0,
        "pie": 1.2
    }
    
    # Obtener valores base
    style_data = style_times.get(style, {"base": 2.0, "multiplier": 1.0})
    size_mult = size_multipliers.get(size, 1.0)
    complexity_mult = complexity_multipliers.get(complexity, 1.0)
    area_mult = area_multipliers.get(body_area, 1.0)
    
    # Calcular tiempo base
    base_time = style_data["base"] * style_data["multiplier"]
    
    # Aplicar multiplicadores
    total_time = base_time * size_mult * complexity_mult * area_mult
    
    # Redondear a 0.5 horas
    total_time = round(total_time * 2) / 2
    
    # Calcular tiempo de curación estimado
    healing_time = estimate_healing_time(style, body_area)
    
    # Calcular número de sesiones recomendado
    sessions = estimate_sessions(total_time, style, size)
    
    return {
        "style": style,
        "size": size,
        "complexity": complexity,
        "body_area": body_area,
        "estimated_time": total_time,
        "healing_time": healing_time,
        "recommended_sessions": sessions,
        "session_duration": round(total_time / sessions, 1) if sessions > 1 else total_time
    }

def estimate_healing_time(style, body_area):
    """
    Estima el tiempo de curación
    """
    
    # Tiempos base por estilo (en semanas)
    style_healing = {
        "fine_line": 2,
        "microrealismo": 2,
        "realismo": 4,
        "tradicional": 3,
        "neo_tradicional": 3,
        "blackwork": 3,
        "blackout": 6,
        "dotwork": 3,
        "geometric": 3,
        "lettering": 2,
        "tribal": 3,
        "japanese": 4
    }
    
    # Ajustes por zona
    area_adjustments = {
        "mano": 1,      # +1 semana
        "pie": 1,       # +1 semana
        "cara": 1,      # +1 semana
        "costilla": 1,  # +1 semana
        "cuello": 1     # +1 semana
    }
    
    base_healing = style_healing.get(style, 3)
    adjustment = area_adjustments.get(body_area, 0)
    
    return base_healing + adjustment

def estimate_sessions(total_time, style, size):
    """
    Estima el número de sesiones recomendado
    """
    
    # Sesiones por tiempo
    if total_time <= 2:
        return 1
    elif total_time <= 4:
        return 2
    elif total_time <= 6:
        return 3
    else:
        return 4
    
    # Ajustes por estilo
    if style in ["blackout", "japanese"] and size in ["L", "XL"]:
        return max(estimate_sessions(total_time, style, size), 3)

def calculate_cost(estimated_time, artist_rate=100, complexity_bonus=0):
    """
    Calcula el costo estimado de la sesión
    
    Args:
        estimated_time: Tiempo estimado en horas
        artist_rate: Tarifa por hora del artista
        complexity_bonus: Bonificación por complejidad (0-50%)
    
    Returns:
        Diccionario con costos desglosados
    """
    
    base_cost = estimated_time * artist_rate
    complexity_cost = base_cost * (complexity_bonus / 100)
    total_cost = base_cost + complexity_cost
    
    return {
        "base_cost": round(base_cost, 2),
        "complexity_bonus": round(complexity_cost, 2),
        "total_cost": round(total_cost, 2),
        "rate_per_hour": artist_rate,
        "estimated_hours": estimated_time
    }

def get_practice_designs():
    """
    Retorna diseños de práctica recomendados
    """
    
    return {
        "line_work": {
            "name": "Trabajo de Líneas",
            "exercises": [
                "Líneas rectas paralelas (diferentes grosores)",
                "Círculos concéntricos",
                "Espirales",
                "Curvas S",
                "Elipses",
                "Rejillas de líneas"
            ],
            "needles": ["3RL", "5RL", "7RL", "9RL"],
            "voltage": "6.5-7.5V",
            "practice_time": "2-4 horas"
        },
        "shading": {
            "name": "Sombras y Degradados",
            "exercises": [
                "Barras de greywash (GW1-GW6)",
                "Degradados circulares",
                "Sombras en formas geométricas",
                "Transiciones suaves",
                "Punto por punto (dotwork)"
            ],
            "needles": ["7RS", "9RS", "11RS", "7CM", "9CM"],
            "voltage": "5.5-6.5V",
            "practice_time": "3-5 horas"
        },
        "packing": {
            "name": "Packing (Relleno)",
            "exercises": [
                "Bloques sólidos negros",
                "Relleno de formas geométricas",
                "Packing en círculos",
                "Transiciones de color",
                "Saturación uniforme"
            ],
            "needles": ["9M1", "11M1", "13M1", "15M1"],
            "voltage": "7.5-8.5V",
            "practice_time": "2-3 horas"
        },
        "lettering": {
            "name": "Lettering",
            "exercises": [
                "Alfabeto básico",
                "Números",
                "Curvas S",
                "Kerning (espaciado)",
                "Diferentes estilos tipográficos"
            ],
            "needles": ["3RL", "5RL", "7RL", "9RL"],
            "voltage": "6.5-7.5V",
            "practice_time": "2-4 horas"
        }
    }

if __name__ == "__main__":
    # Ejemplos de uso
    print("=== Calculadora de Greywash ===")
    greywash = calculate_greywash(10, 6)
    for cup in greywash:
        print(f"{cup['name']}: {cup['black_ml']}ml negro + {cup['water_ml']}ml agua = {cup['total_ml']}ml total")
    
    print("\n=== Estimador de Sesión ===")
    session = estimate_session_time("realismo", "M", 4, "brazo")
    print(f"Tiempo estimado: {session['estimated_time']} horas")
    print(f"Sesiones recomendadas: {session['recommended_sessions']}")
    print(f"Tiempo de curación: {session['healing_time']} semanas")
    
    print("\n=== Cálculo de Costo ===")
    cost = calculate_cost(session['estimated_time'], 120, 20)
    print(f"Costo total: ${cost['total_cost']}")
    
    print("\n=== Diseños de Práctica ===")
    designs = get_practice_designs()
    for category, data in designs.items():
        print(f"\n{data['name']}:")
        for exercise in data['exercises'][:3]:  # Solo primeros 3
            print(f"  - {exercise}")

