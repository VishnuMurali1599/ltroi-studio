# from app.services.roi_calculation_service import ROICalculationService
# from app.schemas.roi import ROIInput

# def test_roi_calculation_service():
#     service = ROICalculationService()
#     input_data = ROIInput(
        
#     )


from app.services.roi_calculation_service import ROICalculationService
from app.schemas.roi import ROIInput, ROIResult

# Assuming 'service' is an instance of ROICalculationService
service = ROICalculationService()

# Example data (replace with actual values)
# input_data = ROIInput(
#     revenue=100000,
#     marketing_costs=20000,
#     fixed_costs=10000,
#     development_time_months=6,
#     other_costs=5000,
#     time_period_months=12
# )

input_data = ROIInput(
    revenue = 1000000,
    investment = 2500000
)

# Call the calculate method
result = service.calculate(input_data)
print(f"ROI Percentage: {result.roi_percentage}")


# 'result' now contains the calculated ROI metrics.
# You can access them like:
# result.net_gain
# result.roi_percentage
# result.revenue_multiple
# print(f"Net Gain: {result.net_gain}")
# print(f"ROI Percentage: {result.roi_percentage}")
# print(f"Revenue Multiple: {result.revenue_multiple}")

