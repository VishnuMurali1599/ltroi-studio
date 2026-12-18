
import pandas as pd


class DataCleaner:

    HIERARCHY_COLUMNS = [
        "Media Type",
        "Product Line",
        "Master Channel",
        "Channel",
        "Platform",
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

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:

        # Always work on a copy
        cleaned_df = df.copy()

        # 1. Standardize column names
        cleaned_df.columns = [
            column.strip()
            for column in cleaned_df.columns
        ]

        # 2. Restore hierarchy continuation
        cleaned_df[self.HIERARCHY_COLUMNS] = (
            cleaned_df[self.HIERARCHY_COLUMNS].ffill()
        )

        # 3. Standardize numeric columns
        for column in self.NUMERIC_COLUMNS:
            cleaned_df[column] = pd.to_numeric(
                cleaned_df[column],
                errors="raise"
            )

        # 4. Remove completely empty rows
        cleaned_df = cleaned_df.dropna(how="all")

        return cleaned_df.reset_index(drop=True)
