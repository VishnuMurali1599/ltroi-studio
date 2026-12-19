from langchain_core.tools import tool
from app.schemas.roi import ROIInput
from app.services.roi_calculation_service import ROICalculationService

service = ROICalculationService()


@tool(args_schema=ROIInput)
def calculate_roi(investment: float, revenue: float) -> dict:
    """
    Calculate marketing ROI metrics (net gain, ROI percentage, and revenue multiple).

    Use this tool when the user asks to calculate ROI
    using marketing investment and generated revenue.
    """
    input_data = ROIInput(investment=investment, revenue=revenue)
    result = service.calculate(input_data)
    return result.model_dump()
