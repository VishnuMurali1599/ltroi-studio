from pydantic import BaseModel, Field, ValidationError
from langchain_core.tools import tool

from pydantic import BaseModel, Field
from langchain_core.tools import tool


class ROIInput(BaseModel):
    investment: float = Field(
        ...,
        gt=0,
        description="Total marketing investment (must be > 0)"
    )
    revenue: float = Field(
        ...,
        ge=0,
        description="Total generated revenue (must be >= 0)"
    )


@tool(args_schema=ROIInput)
def calculate_roi(investment: float, revenue: float) -> float:
    """
    Calculate standard marketing ROI percentage.

    Use this tool when the user asks to calculate ROI
    using marketing investment and generated revenue.
    """
    roi_percentage = ((revenue - investment) / investment) * 100
    return round(roi_percentage, 2)