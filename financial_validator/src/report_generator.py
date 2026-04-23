import pandas as pd
import os
from typing import List, Dict, Any

class ReportGenerator:

    @staticmethod
    def generate(errors: List[Dict[str, Any]], output_path: str, format: str = "xlsx"):
        if not errors:
            print("No se encontraron errores. Generando reporte vacío (Éxito).")
            df_report = pd.DataFrame(columns=["Status"])
            df_report.loc[0, "Status"] = "¡Datos validados correctamente! No se encontraron discrepancias."
        else:
            df_report = pd.DataFrame(errors)

        try:
            # por si la carpeta de destino no existe todavía
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            if format.lower() == "csv":
                df_report.to_csv(output_path, index=False, encoding='utf-8-sig')
                print(f"Reporte generado: {output_path}")
            elif format.lower() == "xlsx":
                df_report.to_excel(output_path, index=False)
                print(f"Reporte generado: {output_path}")
            else:
                print(f"Formato desconocido: {format}. No se pudo generar el reporte.")

        except Exception as e:
            print(f"Error al generar el reporte: {e}")
