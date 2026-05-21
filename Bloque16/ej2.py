"""
Exercise 16.2 - Save and load JSON with x:10, y:20
Author: Melanie Pinos
UNEMI - 22 años
"""

def run():
    print("\n" + "=" * 60)
    print(" Exercise 16.2: JSON - AGREGAR DATOS ")
    print("=" * 60)
    
    import json
    import os
    
    filename = "data.json"
    
    # Mostrar opciones al usuario
    print("\n📁 Archivo JSON: data.json")
    print("\nOpciones:")
    print("  1. Agregar nuevos datos")
    print("  2. Ver todos los datos")
    print("  3. Eliminar archivo")
    print("  0. Salir")
    
    try:
        opcion = int(input("\n► Elige una opción: "))
        
        if opcion == 1:
            # AGREGAR DATOS
            print("\n📝 AGREGAR NUEVOS DATOS")
            
            # Crear archivo si no existe
            if not os.path.exists(filename):
                with open(filename, "w") as file:
                    json.dump([], file)
                print("✅ Archivo creado!")
            
            # Leer datos existentes
            with open(filename, "r") as file:
                datos = json.load(file)
            
            # Ingresar nuevos datos
            print("\n✏️ Ingresa los datos:")
            x = int(input("  Valor de x: "))
            y = int(input("  Valor de y: "))
            
            # Agregar nuevo registro
            nuevo_dato = {"x": x, "y": y}
            datos.append(nuevo_dato)
            
            # Guardar archivo
            with open(filename, "w") as file:
                json.dump(datos, file, indent=2)
            
            print(f"\n✅ Datos agregados: {nuevo_dato}")
            print(f"📊 Total de registros: {len(datos)}")
        
        elif opcion == 2:
            # VER TODOS LOS DATOS
            print("\n📖 LEYENDO ARCHIVO JSON")
            
            if os.path.exists(filename):
                with open(filename, "r") as file:
                    datos = json.load(file)
                
                if datos:
                    print("\n📊 DATOS GUARDADOS:")
                    print("-" * 40)
                    for i, item in enumerate(datos, 1):
                        print(f"  {i}. x = {item['x']}, y = {item['y']}")
                    print("-" * 40)
                    print(f"Total: {len(datos)} registros")
                else:
                    print("\n⚠️ El archivo está vacío")
            else:
                print("\n⚠️ El archivo no existe aún")
        
        elif opcion == 3:
            # ELIMINAR ARCHIVO
            if os.path.exists(filename):
                os.remove(filename)
                print("\n🗑️ Archivo eliminado correctamente")
            else:
                print("\n⚠️ El archivo no existe")
        
        elif opcion == 0:
            print("\n👋 Saliendo...")
        
        else:
            print("\n❌ Opción inválida")
    
    except ValueError:
        print("\n❌ Error: Ingresa un número válido")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    run()