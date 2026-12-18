# It will validate:
# - Required ROI columns.
# - Numeric columns such as Cost, Impression and Sales.
# - Year and Month values.
# - Empty or invalid datasets.
# - Hierarchy consistency.

import pandas as pd

class DataValidator:

    REQUIRED_COLUMNS = [
        "Media Type",
        "Product Line",
        "Master Channel",
        "Channel",
        "Platform",
        "Year",
        "Month",
        "Cost",
        "Impression",
        "Attributed Sales ST",
        "Attributed Sales LT",
        "Weighted Impression",
        "Total Expected Sales",
    ]

    NUMERIC_COLUMNS = [
        "Year",
        "Month",
        "Cost",
        "Impression",
        "Attributed Sales ST",
        "Attributed Sales LT",
        "Weighted Impression",
        "Total Expected Sales",
    ]

    NON_NEGATIVE_COLUMNS = [
        "Cost",
        "Impression",
        "Attributed Sales ST",
        "Attributed Sales LT",
        "Weighted Impression",
        "Total Expected Sales",
    ]


    def validate(self,df:pd.DataFrame) -> dict:

        errors = []

        # 1. Check whether dataframe is empty
        if df.empty:
            return{
                "valid":False,
                "errors": ["Dataset is empty"]
            }


        # 2. Check required columns
        missing_columns = [
            column
            for column in self.REQUIRED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            return {
                "valid": False,
                "errors": [
                    f"Missing required columns: {missing_columns}"
                ]
            }

        # 3. Validate numeric columns
        for column in self.NUMERIC_COLUMNS:

            numeric_values = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            invalid_values = (
                numeric_values.isna()
                | ~numeric_values.map(
                    lambda value: pd.notna(value)
                    and abs(value) != float("inf")
                )
            )

            if invalid_values.any():
                errors.append(
                    f"Column '{column}' contains missing or invalid numeric values."
                )

        # 4. Validate month range
        month_values = pd.to_numeric(
            df["Month"],
            errors="coerce"
        )

        if not month_values.between(1, 12).all():
            errors.append(
                "Month must contain values between 1 and 12."
            )

        # 5. Validate non-negative business metrics
        for column in self.NON_NEGATIVE_COLUMNS:

            values = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            if (values.dropna() < 0).any():
                errors.append(
                    f"Column '{column}' contains negative values."
                )

        return {
            "valid": len(errors) == 0,
            "errors": errors,
        }

