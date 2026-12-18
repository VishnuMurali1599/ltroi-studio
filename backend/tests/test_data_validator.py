
from pathlib import Path

from app.services.data_reader import DataReader
from app.services.data_validator import DataValidator


file_path = Path(
    r"D:\result_sheet_automation_notes\LTROI_Studio_Synthetic_ROI_Sample_2023_2025_new.xlsx"
)

reader = DataReader()
validator = DataValidator()

df = reader.read_file(
    file_bytes=file_path.read_bytes(),
    filename=file_path.name
)
test_df = df.copy()

# test_df.loc[0, "Month"] = 15

# print(validator.validate(test_df))

test_df = df.drop(columns=["Cost"])

print(validator.validate(test_df))

# result = validator.validate(df)

# print("Validation Result:", result)
