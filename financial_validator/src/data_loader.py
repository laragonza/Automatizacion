import pandas as pd
import os
from typing import Optional

class DataLoader:

    @staticmethod
    def load_data(file_path: str) -> Optional[pd.DataFrame]:
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"El archivo no existe: {file_path}")

            ext = os.path.splitext(file_path)[1].lower()

            if ext == '.csv':
                print(f"Cargando archivo CSV: {file_path}")
                df = pd.read_csv(file_path)
            elif ext in ['.xlsx', '.xls']:
                print(f"Cargando archivo Excel: {file_path}")
                df = pd.read_excel(file_path)
            else:
                raise ValueError(f"Formato de archivo no soportado: {ext}. Use CSV o Excel.")

            # quito espacios en los nombres de columna porque dan problemas invisibles
            df.columns = df.columns.str.strip()
            return df

        except Exception as e:
            print(f"Error al cargar el archivo: {e}")
            raise

    @staticmethod
    def detect_file_type(file_path: str) -> str:
        return os.path.splitext(file_path)[1].lower()
