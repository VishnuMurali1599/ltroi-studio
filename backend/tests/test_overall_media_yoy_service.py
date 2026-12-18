
import pandas as pd

from app.services.overall_media_yoy_service import (
    OverallMediaYoYService
)


df = pd.DataFrame({
    "Year": [2023, 2023, 2024, 2024],
    "Cost": [400000, 600000, 500000, 700000],
    "Attributed Sales ST": [600000, 900000, 800000, 1000000],
    "Attributed Sales LT": [200000, 300000, 300000, 400000],
    "Total Expected Sales": [800000, 1200000, 1100000, 1400000]
})

service = OverallMediaYoYService()

result = service.aggregate_yearly_media_metrics(
    df=df,
    base_year=2023,
    comparison_year=2024
)

print("\n========== OVERALL MEDIA YOY RESULT ==========")
print(result)
