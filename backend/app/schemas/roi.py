from pydantic import BaseModel, Field


class ROIInput(BaseModel):
    investment : float = Field(... , description="Initial investment amount")
    revenue : float  = Field(... , gt=0)


class ROIResult(BaseModel):
    investment : float
    revenue : float
    net_gain : float
    roi_percentage : float
    revenue_multiple : float



class MetricComparision(BaseModel):
    base_value : float
    comparision_value : float
    absolute_change : float
    percentage_change : float

class ROIMetricComparision(BaseModel):
    base_roi : float
    comparision_roi : float
    change_percentage_points : float

class OverallMediaYoYServiceResult(BaseModel):
    base_year : int,
    comparision_year : int
    cost : MetricComparision
    total_sales : MetricComparision
    roi : ROIMetricComparision 