"""
Script para obtener el Course ID de Whop usando el API Key
"""

import requests
import json

# API Key proporcionado
API_KEY = "apik_r3Bje9bhSdbop_C2541516_Dk2izj5vXRvKz3gGwUXmE3nj_Tn4lsGuz4y1tNzsW8g"

# Headers para la API
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def get_courses():
    """Obtiene todos los cursos de la cuenta"""
    url = "https://api.whop.com/api/v1/courses"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        courses = response.json()
        
        print("📚 Cursos encontrados:\n")
        
        if isinstance(courses, dict) and 'data' in courses:
            courses_list = courses['data']
        else:
            courses_list = courses if isinstance(courses, list) else []
        
        for course in courses_list:
            course_id = course.get('id', 'N/A')
            course_title = course.get('title', 'Sin título')
            
            print(f"ID: {course_id}")
            print(f"Título: {course_title}")
            print(f"Datos completos: {json.dumps(course, indent=2)}")
            print("-" * 50)
        
        return courses_list
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error en la solicitud: {e}")
        return None


def get_experiences():
    """Obtiene todas las experiencias (que contienen cursos)"""
    url = "https://api.whop.com/api/v1/experiences"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        experiences = response.json()
        
        print("🎓 Experiencias encontradas:\n")
        
        if isinstance(experiences, dict) and 'data' in experiences:
            exp_list = experiences['data']
        else:
            exp_list = experiences if isinstance(experiences, list) else []
        
        for exp in exp_list:
            exp_id = exp.get('id', 'N/A')
            exp_title = exp.get('title', 'Sin título')
            
            print(f"ID: {exp_id}")
            print(f"Título: {exp_title}")
            print(f"Datos: {json.dumps(exp, indent=2)}")
            print("-" * 50)
        
        return exp_list
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error en la solicitud: {e}")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("Obteniendo información de cursos de Whop...")
    print("=" * 60)
    print()
    
    # Intentar obtener cursos
    print("Intentando obtener cursos directamente...\n")
    courses = get_courses()
    
    print("\n" + "=" * 60)
    print("Intentando obtener experiencias...\n")
    experiences = get_experiences()
    
    print("\n" + "=" * 60)
    print("✅ Búsqueda completada")
    print("=" * 60)
