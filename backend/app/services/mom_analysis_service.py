
import pandas as pd


class MoMAnalysisService:

    METRICS = [
        "Cost",
        "Attributed Sales ST",
        "Attributed Sales LT",
        "Total Expected Sales",
    ]

    def analyze_monthly_performance(
        self,
        df: pd.DataFrame,
        base_year: int,
        base_month: int,
        comparison_year: int,
        comparison_month: int
    ) -> dict:

        required_cols = ["Year", "Month", *self.METRICS]

        # 1. Validate required columns
        missing_cols = [
            col for col in required_cols if col not in df.columns
        ]

        if missing_cols:
            raise ValueError(
                f"Missing required columns: {missing_cols}"
            )

        # 2. Validate months
        if not 1 <= base_month <= 12:
            raise ValueError("Base month must be between 1 and 12.")

        if not 1 <= comparison_month <= 12:
            raise ValueError(
                "Comparison month must be between 1 and 12."
            )

        # 3. Validate consecutive months
        base_period = pd.Period(
            f"{base_year}-{base_month:02d}", freq="M"
        )

        comparison_period = pd.Period(
            f"{comparison_year}-{comparison_month:02d}", freq="M"
        )

        if comparison_period != base_period + 1:
            raise ValueError(
                "MoM comparison requires consecutive months."
            )

        # 4. Filter both periods
        base_df = df[
            (df["Year"] == base_year) &
            (df["Month"] == base_month)
        ]

        comparison_df = df[
            (df["Year"] == comparison_year) &
            (df["Month"] == comparison_month)
        ]

        if base_df.empty:
            raise ValueError("No data found for base month.")

        if comparison_df.empty:
            raise ValueError("No data found for comparison month.")

        # 5. Aggregate metrics
        base_totals = base_df[self.METRICS].sum()
        comparison_totals = comparison_df[self.METRICS].sum()

        # 6. Calculate MoM changes
        metric_results = {}

        for metric in self.METRICS:

            base_value = float(base_totals[metric])
            comparison_value = float(comparison_totals[metric])

            absolute_change = comparison_value - base_value

            percentage_change = (
                (absolute_change / base_value) * 100
                if base_value != 0
                else None
            )

            metric_results[metric] = {
                "base_value": round(base_value, 2),
                "comparison_value": round(comparison_value, 2),
                "absolute_change": round(absolute_change, 2),
                "percentage_change": (
                    round(percentage_change, 2)
                    if percentage_change is not None
                    else None
                )
            }

        # 7. Calculate ROI for both months
        base_cost = float(base_totals["Cost"])
        comparison_cost = float(comparison_totals["Cost"])

        base_sales = float(base_totals["Total Expected Sales"])
        comparison_sales = float(
            comparison_totals["Total Expected Sales"]
        )

        base_roi = (
            ((base_sales - base_cost) / base_cost) * 100
            if base_cost > 0 else None
        )

        comparison_roi = (
            ((comparison_sales - comparison_cost) /
             comparison_cost) * 100
            if comparison_cost > 0 else None
        )

        roi_difference = (
            comparison_roi - base_roi
            if base_roi is not None and comparison_roi is not None
            else None
        )

        # 8. Return results
        return {
            "base_period": str(base_period),
            "comparison_period": str(comparison_period),
            "metric_comparison": metric_results,
            "roi": {
                "base_roi": (
                    round(base_roi, 2)
                    if base_roi is not None else None
                ),
                "comparison_roi": (
                    round(comparison_roi, 2)
                    if comparison_roi is not None else None
                ),
                "change_percentage_points": (
                    round(roi_difference, 2)
                    if roi_difference is not None else None
                )
            }
        }
