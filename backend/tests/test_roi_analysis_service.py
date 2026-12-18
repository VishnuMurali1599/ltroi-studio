
from pathlib import Path

from app.services.roi_analysis_service import ROIAnalysisService


file_path = Path(
    r"D:\result_sheet_automation_notes\LTROI_Studio_Synthetic_ROI_Sample_2023_2025_new.xlsx"
)

service = ROIAnalysisService()

result = service.analyze_file(
    file_bytes=file_path.read_bytes(),
    filename=file_path.name,
    user_question=(
        "Explain the ROI result and summarize "
        "the marketing performance."
    ),
)

print("\n========== LTROI STUDIO RESULT ==========")

for key, value in result.items():
    print(f"\n{key}: {value}")
