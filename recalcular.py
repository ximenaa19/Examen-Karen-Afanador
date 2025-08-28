import json
import os 

def recalcular_aprobacion():
    
    with open ("config_evaluacion.json", "r", encoding="utf-8") as f
    data = json.load(f) 

    campers = data.get ("campers", [])
    pesos = data.get ("pesos", {})
    umbral = data.get("umbral", 60)

sumaPesos = sum(pesos.values()):

