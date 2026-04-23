import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from src.data_loader import DataLoader
from src.validator import FinancialValidator
from src.report_generator import ReportGenerator
from src import config

app = FastAPI(title="Financial Validator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

TEMP_DIR = "temp_uploads"
os.makedirs(TEMP_DIR, exist_ok=True)


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(TEMP_DIR, file.filename)

    try:
        content = await file.read()
        with open(file_path, "wb") as buffer:
            buffer.write(content)

        data = DataLoader.load_data(file_path)
        if data is None:
            raise HTTPException(status_code=400, detail="Error al cargar el archivo.")

        # si faltan columnas lo digo con detalle para que se entienda
        missing = [c for c in config.EXPECTED_COLUMNS if c not in data.columns]
        if missing:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Columnas faltantes: {missing}. "
                    f"Columnas encontradas en el archivo: {list(data.columns)}"
                )
            )

        validator = FinancialValidator(data, config.VALIDATION_RULES)
        errors = validator.validate()

        report_name = f"report_{file.filename}.{config.REPORT_FORMAT}"
        report_path = os.path.join(TEMP_DIR, report_name)
        ReportGenerator.generate(errors, report_path, format=config.REPORT_FORMAT)

        return {
            "filename": file.filename,
            "status": "success",
            "message": "Archivo procesado correctamente",
            "error_count": len(errors),
            "errors": errors,
            "report_url": f"/download/{report_name}"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/download/{filename}")
async def download_file(filename: str):
    file_path = os.path.join(TEMP_DIR, filename)
    if os.path.exists(file_path):
        return FileResponse(file_path, filename=filename)
    raise HTTPException(status_code=404, detail="Archivo no encontrado")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
