
import pandas as pd

from app.services.channel_yoy_service import ChannelYoYService


df = pd.DataFrame({
    "Year": [2023, 2023, 2023, 2024, 2024, 2024],
    "Channel": [
        "TV", "Meta", "YouTube",
        "TV", "Meta", "YouTube"
    ],
    "Cost": [
        400000, 300000, 200000,
        500000, 350000, 250000
    ],
    "Attributed Sales ST": [
        600000, 450000, 300000,
        750000, 550000, 400000
    ],
    "Attributed Sales LT": [
        200000, 150000, 100000,
        250000, 200000, 150000
    ],
    "Total Expected Sales": [
        800000, 600000, 400000,
        1000000, 750000, 550000
    ]
})

service = ChannelYoYService()

result = service.aggregate_channel_yearly_metric(
    df=df,
    base_year=2023,
    comparison_year=2024
)

print("\n========== CHANNEL YOY RESULT ==========")

for channel, data in result["channel_results"].items():

    print(f"\nChannel: {channel}")
    print("Metrics:", data["metrics"])
    print("ROI:", data["roi"])
