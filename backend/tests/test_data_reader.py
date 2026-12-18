
from pathlib import Path

from app.services.data_reader import DataReader


reader = DataReader()

file_path = Path(
    r"D:\result_sheet_automation_notes\LTROI_Studio_Synthetic_ROI_Sample_2023_2025_new.xlsx"
)

file_bytes = file_path.read_bytes()

df = reader.read_file(
    file_bytes=file_bytes,
    filename=file_path.name
)

print("Rows and columns:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head())
