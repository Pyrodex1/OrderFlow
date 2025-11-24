#!/usr/bin/env python3
"""
Script para probar si el build funcionará en Vercel
Equivalente a 'npm run build' para proyectos Python/Flask
"""

import os
import sys
import subprocess
import importlib.util
from pathlib import Path

def test_imports():
    """Prueba que todas las dependencias se puedan importar"""
    print("🔍 Probando imports...")
    
    required_modules = [
        'flask',
        'pandas',
        'openpyxl',
        'numpy',
        'dotenv',
        'jinja2',
        'werkzeug'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            failed_imports.append(module)
    
    return len(failed_imports) == 0

def test_app_startup():
    """Prueba que la aplicación se pueda inicializar"""
    print("\n🚀 Probando inicialización de la app...")
    
    try:
        # Configurar variables de entorno para testing
        os.environ['FLASK_ENV'] = 'production'
        os.environ['FLASK_DEBUG'] = 'False'
        os.environ['SECRET_KEY'] = 'test-key-for-build-verification'
        
        # Importar la aplicación
        from app import app
        
        # Probar que la app se puede crear
        with app.app_context():
            print("  ✅ App inicializada correctamente")
            
        # Probar las rutas principales
        with app.test_client() as client:
            response = client.get('/')
            if response.status_code == 200:
                print("  ✅ Ruta principal (/) funciona")
            else:
                print(f"  ❌ Ruta principal falló: {response.status_code}")
                return False
                
        return True
        
    except Exception as e:
        print(f"  ❌ Error al inicializar app: {e}")
        return False

def test_file_structure():
    """Verifica que todos los archivos necesarios existan"""
    print("\n📁 Verificando estructura de archivos...")
    
    required_files = [
        'app.py',
        'wsgi.py',
        'requirements.txt',
        'vercel.json',
        'productos.json',
        'templates/index.html',
        'static/css/style.css'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - FALTA")
            missing_files.append(file_path)
    
    return len(missing_files) == 0

def test_wsgi_entry():
    """Prueba el punto de entrada WSGI"""
    print("\n🔧 Probando punto de entrada WSGI...")
    
    try:
        from wsgi import app
        print("  ✅ WSGI importa correctamente")
        
        # Verificar que es una aplicación Flask válida
        if hasattr(app, 'wsgi_app'):
            print("  ✅ Es una aplicación WSGI válida")
            return True
        else:
            print("  ❌ No es una aplicación WSGI válida")
            return False
            
    except Exception as e:
        print(f"  ❌ Error en WSGI: {e}")
        return False

def test_environment_config():
    """Verifica la configuración de entorno"""
    print("\n⚙️  Verificando configuración...")
    
    # Verificar que .env.example existe
    if Path('.env.example').exists():
        print("  ✅ .env.example existe")
    else:
        print("  ❌ .env.example falta")
        return False
    
    # Verificar que .env no está en el repo (debe estar en .gitignore)
    if Path('.gitignore').exists():
        with open('.gitignore', 'r') as f:
            gitignore_content = f.read()
            if '.env' in gitignore_content:
                print("  ✅ .env está en .gitignore")
            else:
                print("  ❌ .env NO está en .gitignore")
                return False
    
    return True

def main():
    """Ejecuta todas las pruebas"""
    print("🧪 VERIFICACIÓN DE BUILD PARA VERCEL")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Estructura de archivos", test_file_structure),
        ("Configuración", test_environment_config),
        ("Punto WSGI", test_wsgi_entry),
        ("Inicialización de app", test_app_startup),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Error en {test_name}: {e}")
            results.append((test_name, False))
    
    # Resumen
    print("\n" + "=" * 50)
    print("📊 RESUMEN DE PRUEBAS:")
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status} - {test_name}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 ¡TODAS LAS PRUEBAS PASARON!")
        print("✅ Tu proyecto está listo para Vercel")
        print("\nPróximos pasos:")
        print("1. Sube tu código a GitHub")
        print("2. Conecta el repo en Vercel")
        print("3. Configura las variables de entorno")
        print("4. ¡Deploy!")
        return 0
    else:
        print("❌ ALGUNAS PRUEBAS FALLARON")
        print("🔧 Revisa los errores arriba antes de hacer deploy")
        return 1

if __name__ == "__main__":
    sys.exit(main())
