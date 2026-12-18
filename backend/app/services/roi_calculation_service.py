from app.schemas.roi import ROIInput,ROIResult

class ROICalculationService:
    def __init__(self):
        pass

    def calculate(self,data:ROIInput) -> ROIResult:
        net_gain = data.revenue - data.investment
        roi_percentage = (net_gain / data.investment) * 100
        revenue_multiple = (data.revenue / data.investment)
        roi = (data.revenue/data.investment)

        return ROIResult(
            investment=data.investment,
            revenue=data.revenue,
            net_gain=round(net_gain, 2),
            roi_percentage=round(roi_percentage, 2),
            revenue_multiple=round(revenue_multiple, 2),
        )