
from pathlib import Path

from app.services.data_reader import DataReader
from app.services.data_validator import DataValidator
from app.services.data_cleaner import DataCleaner


file_path = Path(
    r"D:\result_sheet_automation_notes\LTROI_Studio_Synthetic_ROI_Sample_2023_2025_new.xlsx"
)

reader = DataReader()
validator = DataValidator()
cleaner = DataCleaner()

df = reader.read_file(
    file_bytes=file_path.read_bytes(),
    filename=file_path.name
)

validation_result = validator.validate(df)

if not validation_result["valid"]:
    raise ValueError(validation_result["errors"])

cleaned_df = cleaner.clean(df)

print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)
print(cleaned_df.head(10))

print("\nHierarchy null counts:")
print(cleaned_df[cleaner.HIERARCHY_COLUMNS].isna().sum())
