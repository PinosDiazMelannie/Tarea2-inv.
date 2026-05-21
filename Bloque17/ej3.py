"""
Exercise 17.3 - ExportarMixin with json and csv export
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 17.3: ExportarMixin")
    print("=" * 50)
    
    import json
    
    class ExportarMixin:
        def exportar_json(self, datos: dict) -> str:
            return json.dumps(datos, indent=2, ensure_ascii=False)
        
        def exportar_csv(self, datos: list, headers: list = None) -> str:
            if not datos:
                return ""
            
            if headers is None:
                headers = list(datos[0].keys())
            
            lines = [",".join(headers)]
            
            for item in datos:
                row = [str(item.get(h, "")) for h in headers]
                lines.append(",".join(row))
            
            return "\n".join(lines)
    
    class Reporte(ExportarMixin):
        def __init__(self, titulo: str, datos: dict, ventas: list):
            self.titulo = titulo
            self.datos = datos
            self.ventas = ventas
        
        def exportar_reporte(self):
            print(f"\n📊 Reporte: {self.titulo}")
            print("-" * 40)
            
            print("\n📌 JSON Export:")
            print(self.exportar_json(self.datos))
            
            print("\n📌 CSV Export:")
            print(self.exportar_csv(self.ventas))
    
    datos_info = {
        "empresa": "UNEMI",
        "año": 2026,
        "total_ventas": 15000
    }
    
    ventas = [
        {"producto": "Laptop", "cantidad": 5, "precio": 900},
        {"producto": "Mouse", "cantidad": 10, "precio": 25},
        {"producto": "Teclado", "cantidad": 7, "precio": 45}
    ]
    
    reporte = Reporte("Ventas 2026", datos_info, ventas)
    reporte.exportar_reporte()
    
    print("\n💡 Mixin allows exporting data to multiple formats!")