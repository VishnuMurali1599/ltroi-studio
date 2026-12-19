
import pandas as pd

from app.services.stlt_analysis_service import STLTAnalysisService


df = pd.DataFrame({
    "Year": [2023, 2023, 2024, 2024],
    "Attributed Sales ST": [600000, 900000, 800000, 1000000],
    "Attributed Sales LT": [200000, 300000, 300000, 400000]
})

service = STLTAnalysisService()

result = service.analyze_st_lt_performance(df)

print("\n========== ST VS LT RESULT ==========")
print(result)
