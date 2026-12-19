
import pandas as pd


class ChannelYoYService:

    METRICS = [
        "Cost",
        "Attributed Sales ST",
        "Attributed Sales LT",
        "Total Expected Sales",
    ]

    def aggregate_channel_yearly_metric(
        self,
        df: pd.DataFrame,
        base_year: int,
        comparison_year: int
    ) -> dict:

        required_cols = ["Year", "Channel", *self.METRICS]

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
            raise ValueError(
                "Base year and comparison year must be different."
            )

        # 3. Filter both years
        filtered_df = df[
            df["Year"].isin([base_year, comparison_year])
        ].copy()

        # 4. Check whether both years exist
        available_years = set(filtered_df["Year"].unique())

        missing_years = {
            base_year, comparison_year
        } - available_years

        if missing_years:
            raise ValueError(
                f"No data found for years: {sorted(missing_years)}"
            )

        # 5. Validate channel names
        if filtered_df["Channel"].isna().any():
            raise ValueError(
                "Channel contains missing values."
            )

        # 6. Aggregate metrics by Year and Channel
        aggregated_df = (
            filtered_df.groupby(
                ["Year", "Channel"]
            )[self.METRICS]
            .sum()
            .reset_index()
        )

        # 7. Identify all channels
        channels = aggregated_df['Channel'].unique()

        channel_results = {}

        # 8. Calculate metrics separately for each channel\

        for channel in channels:

            channel_df = aggregated_df[
                aggregated_df['Channel'] == channel
            ].set_index("Year")

            # Ensure both years exist for this channel
            channel_df =channel_df.reindex(
                [base_year,comparison_year],
                fill_value = 0
            )

        # 9. Calculate YoY changes for each metric

        metric_results ={}

        for metric in self.METRICS:

            base_value = float(
                channel_df.loc[base_year,metric]
            )
            comparison_value =float(
                channel_df.loc[comparison_year,metric]
            )

            absolute_change = comparison_value - base_value

            percentage_change = (
                (absolute_change / base_value) * 100
                if base_value != 0
                else None
            )

            metric_results[metric] = {
                    "base_value": round(base_value, 2),
                    "comparison_value": round(
                        comparison_value, 2
                    ),
                    "absolute_change": round(
                        absolute_change, 2
                    ),
                    "percentage_change": (
                        round(percentage_change, 2)
                        if percentage_change is not None
                        else None
                    )
            }
        
        # 10. Calculate ROI for this channel
        base_cost = float(
            channel_df.loc[base_year, "Cost"]
        )

        comparison_cost = float(
            channel_df.loc[comparison_year, "Cost"]
        )

        base_sales = float(
            channel_df.loc[
                base_year, "Total Expected Sales"
            ]
        )

        comparison_sales = float(
            channel_df.loc[
                comparison_year, "Total Expected Sales"
            ]
        )

        base_roi = (
            ((base_sales - base_cost) / base_cost) * 100
            if base_cost > 0
            else None
        )

        comparison_roi = (
            ((comparison_sales - comparison_cost) /
                comparison_cost) * 100
            if comparison_cost > 0
            else None
        )

        roi_difference = (
            comparison_roi - base_roi
            if base_roi is not None
            and comparison_roi is not None
            else None
        )

        # 11. Store channel result
        channel_results[channel] = {
            "metrics": metric_results,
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

        # 12. Return final result
        return {
            "base_year": base_year,
            "comparison_year": comparison_year,
            "channel_results": channel_results
        }