import pandas as pd
# 1. Accept a cleaned Pandas DataFrame.
# 2. Accept base_year and comparison_year.
# 3. Filter records for both years using the Year column.
# 4. Aggregate these metrics across all media:
#    - Cost
#    - Attributed Sales ST
#    - Attributed Sales LT
#    - Total Expected Sales
# 5. Calculate YoY absolute and percentage changes.
# 6. Calculate ROI for both years.
# 7. Calculate the ROI difference in percentage points.
# 8. Handle missing years and zero denominators safely.

class OverallMediaYoYService:

    METRICS = [
        "Cost",
        "Attributed Sales ST",
        "Attributed Sales LT",
        "Total Expected Sales",
    ]

    def aggregate_yearly_media_metrics(
        self,
        df: pd.DataFrame,
        base_year: int,
        comparison_year: int
    ) -> dict:
        """
        Filters a cleaned DataFrame for base_year and comparison_year,
        aggregates overall media metrics, and calculates YoY changes
        and ROI.
        """

        required_cols = ["Year", *self.METRICS]

        # 1. Validate required columns
        missing_cols = [
            col for col in required_cols if col not in df.columns
        ]

        if missing_cols:
            raise ValueError(
                f"Missing required columns: {missing_cols}"
            )

        # 2. Validate years
        if base_year == comparison_year:
            raise ValueError("Base year and comparison year must be different.")

        # 3. Filter records for both years
        filtered_df = df[
            df["Year"].isin([base_year, comparison_year])
        ]

        # 4. Check whether both years exist
        available_years = set(filtered_df["Year"].unique())
        missing_years = {
            base_year, comparison_year
        } - available_years

        if missing_years:
            raise ValueError(
                f"No data found for years: {sorted(missing_years)}"
            )

        # 5. Aggregate metrics across all media
        aggregated_df = (
            filtered_df.groupby("Year")[self.METRICS]
            .sum()
            .reindex([base_year, comparison_year])
        )

        # 6. Calculate YoY changes
        yoy_changes = {}

        for metric in self.METRICS:

            base_value = float(aggregated_df.loc[base_year, metric])
            comparison_value = float(
                aggregated_df.loc[comparison_year, metric]
            )

            absolute_change = comparison_value - base_value

            percentage_change = (
                (absolute_change / base_value) * 100
                if base_value != 0
                else None
            )

            yoy_changes[metric] = {
                "base_value": round(base_value, 2),
                "comparison_value": round(comparison_value, 2),
                "absolute_change": round(absolute_change, 2),
                "percentage_change": (
                    round(percentage_change, 2)
                    if percentage_change is not None
                    else None
                )
            }

        # 7. Calculate ROI for both years
        base_cost = float(aggregated_df.loc[base_year, "Cost"])
        comparison_cost = float(
            aggregated_df.loc[comparison_year, "Cost"]
        )

        base_sales = float(
            aggregated_df.loc[base_year, "Total Expected Sales"]
        )

        comparison_sales = float(
            aggregated_df.loc[comparison_year, "Total Expected Sales"]
        )

        base_roi = (
            ((base_sales - base_cost) / base_cost) * 100
            if base_cost > 0
            else None
        )

        comparison_roi = (
            ((comparison_sales - comparison_cost) / comparison_cost) * 100
            if comparison_cost > 0
            else None
        )

        roi_difference = (
            comparison_roi - base_roi
            if base_roi is not None and comparison_roi is not None
            else None
        )

        # 8. Return final result
        # You can also return from pydatnic schema try that also
        return {
            "base_year": base_year,
            "comparison_year": comparison_year,
            "yearly_metrics": aggregated_df.reset_index().to_dict(
                orient="records"
            ),
            "yoy_changes": yoy_changes,
            "roi": {
                "base_roi": (
                    round(base_roi, 2)
                    if base_roi is not None
                    else None
                ),
                "comparison_roi": (
                    round(comparison_roi, 2)
                    if comparison_roi is not None
                    else None
                ),
                "change_percentage_points": (
                    round(roi_difference, 2)
                    if roi_difference is not None
                    else None
                )
            }
        }
