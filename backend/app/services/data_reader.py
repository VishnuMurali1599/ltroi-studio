from pathlib import Path
from io import BytesIO, StringIO

import pandas as pd


class DataReader:

    def read_file(self, file_bytes: bytes, filename: str) -> pd.DataFrame:

        extension = Path(filename).suffix.lower()

        if extension == ".csv":
            df = pd.read_csv(BytesIO(file_bytes))

        elif extension in {".xlsx", ".xls"}:
            df = pd.read_excel(BytesIO(file_bytes))

        else:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        if df.empty:
            raise ValueError("Uploaded file contains no data.")

        return df
