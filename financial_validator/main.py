import os
import sys
from src.data_loader import DataLoader
from src.validator import FinancialValidator
from src.report_generator import ReportGenerator
from src import config


def banner():
    print("=" * 60)
    print("      SISTEMA DE VALIDACIÓN DE DATOS FINANCIEROS (v2.0)")
    print("=" * 60)


def main():
    banner()

    file_path = input("\n>>> Indique la ruta del archivo (CSV o Excel): ").strip()

    if not file_path:
        print("Error: No se ha indicado ninguna ruta.")
        return

    data = DataLoader.load_data(file_path)
    if data is None:
        print("Terminando ejecución por error en la carga de datos.")
        return

    print(f"\nDatos cargados correctamente  |  {len(data)} filas  |  {len(data.columns)} columnas")

    # compruebo que estén todas las columnas que espero
    missing_cols = [c for c in config.EXPECTED_COLUMNS if c not in data.columns]
    if missing_cols:
        print(f"\n[Error] El archivo no contiene las columnas esperadas: {missing_cols}")
        return

    print(f"\nColumnas validadas: {config.EXPECTED_COLUMNS}")
    print("Reglas aplicadas:")
    print(f"  [Obligatorias]   {config.VALIDATION_RULES['required_columns']}")
    print(f"  [Formato fecha]  {config.VALIDATION_RULES['date_columns']}")
    print(f"  [No negativos]   {config.VALIDATION_RULES['nonneg_columns']}")

    print("\nIniciando validación...")
    validator = FinancialValidator(data, config.VALIDATION_RULES)
    errors = validator.validate()

    print(f"Validación finalizada  |  {len(errors)} error(es) detectado(s).")

    output_dir = os.path.dirname(os.path.abspath(file_path))
    report_name = f"{config.REPORT_FILE_NAME}.{config.REPORT_FORMAT}"
    report_path = os.path.join(output_dir, report_name)

    ReportGenerator.generate(errors, report_path, format=config.REPORT_FORMAT)

    print("=" * 60)
    print("¡Proceso completado!")
    print(f"Informe disponible en: {report_path}")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nEjecución cancelada por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError inesperado: {e}")
