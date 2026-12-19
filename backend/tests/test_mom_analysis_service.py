
import pandas as pd

from app.services.mom_analysis_service import MoMAnalysisService


df = pd.DataFrame({
    "Year": [2024, 2024],
    "Month": [1, 2],
    "Cost": [100000, 120000],
    "Attributed Sales ST": [150000, 180000],
    "Attributed Sales LT": [50000, 70000],
    "Total Expected Sales": [200000, 250000]
})

service = MoMAnalysisService()

result = service.analyze_monthly_performance(
    df=df,
    base_year=2024,
    base_month=1,
    comparison_year=2024,
    comparison_month=2
)

print("\n========== MONTH OVER MONTH RESULT ==========")
print(result)
