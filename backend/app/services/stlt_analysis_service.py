
import pandas as pd


class STLTAnalysisService:

    METRICS = [
        "Attributed Sales ST",
        "Attributed Sales LT",
    ]

    def analyze_st_lt_performance(
        self,
        df: pd.DataFrame
    ) -> dict:

        required_cols = ["Year", *self.METRICS]

        # 1. Validate required columns
        missing_cols = [
            col for col in required_cols if col not in df.columns
        ]

        if missing_cols:
            raise ValueError(
                f"Missing required columns: {missing_cols}"
            )

        # 2. Aggregate ST and LT sales by year
        aggregated_df = (
            df.groupby("Year")[self.METRICS]
            .sum()
            .reset_index()
            .sort_values("Year")
        )

        if aggregated_df.empty:
            raise ValueError("No data available for ST/LT analysis.")

        yearly_results = {}

        # 3. Calculate ST/LT metrics for each year
        for _, row in aggregated_df.iterrows():

            year = int(row["Year"])

            st_sales = float(row["Attributed Sales ST"])
            lt_sales = float(row["Attributed Sales LT"])

            total_sales = st_sales + lt_sales

            # 4. Calculate ST and LT contribution percentages
            st_percentage = (
                (st_sales / total_sales) * 100
                if total_sales > 0 else None
            )

            lt_percentage = (
                (lt_sales / total_sales) * 100
                if total_sales > 0 else None
            )

            # 5. Calculate LT-to-ST ratio
            lt_to_st_ratio = (
                lt_sales / st_sales
                if st_sales > 0 else None
            )

            # 6. Store yearly results
            yearly_results[year] = {
                "st_sales": round(st_sales, 2),
                "lt_sales": round(lt_sales, 2),
                "total_attributed_sales": round(total_sales, 2),
                "st_percentage": (
                    round(st_percentage, 2)
                    if st_percentage is not None else None
                ),
                "lt_percentage": (
                    round(lt_percentage, 2)
                    if lt_percentage is not None else None
                ),
                "lt_to_st_ratio": (
                    round(lt_to_st_ratio, 4)
                    if lt_to_st_ratio is not None else None
                )
            }

        # 7. Calculate overall ST/LT performance
        total_st = float(aggregated_df["Attributed Sales ST"].sum())
        total_lt = float(aggregated_df["Attributed Sales LT"].sum())

        overall_total = total_st + total_lt

        overall_st_percentage = (
            (total_st / overall_total) * 100
            if overall_total > 0 else None
        )

        overall_lt_percentage = (
            (total_lt / overall_total) * 100
            if overall_total > 0 else None
        )

        overall_ratio = (
            total_lt / total_st
            if total_st > 0 else None
        )

        # 8. Return results
        return {
            "yearly_results": yearly_results,
            "overall_results": {
                "total_st_sales": round(total_st, 2),
                "total_lt_sales": round(total_lt, 2),
                "total_attributed_sales": round(overall_total, 2),
                "st_percentage": (
                    round(overall_st_percentage, 2)
                    if overall_st_percentage is not None else None
                ),
                "lt_percentage": (
                    round(overall_lt_percentage, 2)
                    if overall_lt_percentage is not None else None
                ),
                "lt_to_st_ratio": (
                    round(overall_ratio, 4)
                    if overall_ratio is not None else None
                )
            }
        }
