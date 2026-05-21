"""
Exercise 17.1 - PromedioMixin with calcular_promedio
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 17.1: PromedioMixin")
    print("=" * 50)
    
    class PromedioMixin:
        def calcular_promedio(self, notas: list) -> float:
            if not notas:
                return 0.0
            return sum(notas) / len(notas)
    
    class Estudiante(PromedioMixin):
        def __init__(self, nombre: str, notas: list = None):
            self.nombre = nombre
            self.notas = notas if notas is not None else []
        
        def mostrar_promedio(self):
            promedio = self.calcular_promedio(self.notas)
            print(f"  {self.nombre}: notas {self.notas} → promedio = {promedio:.2f}")
    
    print("\n📌 Using PromedioMixin in Estudiante class:")
    
    estudiante1 = Estudiante("Melannie", [8, 9, 10])
    estudiante2 = Estudiante("Carlos", [7, 8, 9, 8])
    estudiante3 = Estudiante("Ana")
    
    estudiante1.mostrar_promedio()
    estudiante2.mostrar_promedio()
    estudiante3.mostrar_promedio()
    
    print("\n💡 Mixin adds calcular_promedio functionality to any class!")