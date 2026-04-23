import pandas as pd
from typing import List, Dict, Any


class FinancialValidator:

    def __init__(self, data: pd.DataFrame, rules: Dict):
        self.data = data
        self.rules = rules
        self.errors: List[Dict[str, Any]] = []

    def validate(self) -> List[Dict[str, Any]]:
        self._check_nulls()
        self._check_duplicates()
        self._check_nonnegative()
        self._check_date_formats()
        return self.errors

    def _check_nulls(self):
        for col in self.rules.get("required_columns", []):
            if col not in self.data.columns:
                continue
            series = self.data[col]
            if series.dtype == object:
                null_mask = series.isnull() | (series.str.strip() == "")
            else:
                null_mask = series.isnull()
            for idx in self.data[null_mask].index:
                self.errors.append({
                    "Fila": int(idx + 2),
                    "Columna": col,
                    "Tipo de Error": "Valor Nulo / Vacío",
                    "Descripción": f"La columna '{col}' no puede estar vacía.",
                    "Valor": repr(series.iloc[idx]),
                })

    def _check_duplicates(self):
        id_cols = [c for c in self.rules.get("id_columns", []) if c in self.data.columns]
        if not id_cols:
            return
        duplicates = self.data[self.data.duplicated(subset=id_cols, keep=False)]
        for idx in duplicates.index:
            self.errors.append({
                "Fila": int(idx + 2),
                "Columna": ", ".join(id_cols),
                "Tipo de Error": "Registro Duplicado",
                "Descripción": f"Trade_Id duplicado: {self.data.loc[idx, id_cols[0]]}",
                "Valor": str(self.data.loc[idx, id_cols].to_dict()),
            })

    def _check_nonnegative(self):
        for col in self.rules.get("nonneg_columns", []):
            if col not in self.data.columns:
                continue
            numeric = pd.to_numeric(self.data[col], errors="coerce")
            non_null = self.data[col].notnull().sum()
            if non_null > 0 and numeric.notnull().sum() / non_null < 0.5:
                continue
            for idx in self.data[numeric < 0].index:
                self.errors.append({
                    "Fila": int(idx + 2),
                    "Columna": col,
                    "Tipo de Error": "Valor Negativo",
                    "Descripción": f"La columna '{col}' no admite valores negativos.",
                    "Valor": str(self.data.loc[idx, col]),
                })

    def _check_date_formats(self):
        for col in self.rules.get("date_columns", []):
            if col not in self.data.columns:
                continue
            series = self.data[col]
            # si viene de excel ya está parseado como datetime, me lo salto
            if pd.api.types.is_datetime64_any_dtype(series):
                continue
            parsed = pd.to_datetime(series, errors="coerce", dayfirst=False)
            invalid_mask = parsed.isnull() & series.notnull()
            for idx in self.data[invalid_mask].index:
                self.errors.append({
                    "Fila": int(idx + 2),
                    "Columna": col,
                    "Tipo de Error": "Formato de Fecha Inválido",
                    "Descripción": f"El valor en '{col}' no es una fecha válida.",
                    "Valor": str(series.iloc[idx]),
                })
