from app.services.data_reader import DataReader
from app.services.data_validator import DataValidator
from app.services.data_cleaner import DataCleaner
from app.agents.roi_agent import ROIAnalysisAgent
from app.tools.roi_tools import calculate_roi



class ROIAnalysisService():

    def __init__(self):
        self.reader = DataReader()
        self.validator = DataValidator()
        self.cleaner = DataCleaner()
        self.agent = ROIAnalysisAgent()

    def analyze_file(
        self,
        file_bytes:bytes,
        filename:str,
        user_question:str) -> dict:


    # Step 1: Read uploaded file
        df = self.reader.read_file(
            file_bytes=file_bytes,
            filename=filename,
        )

    # Step 2: Validate dataset
        validation = self.validator.validate(df)

        if not validation["valid"]:
            raise ValueError(validation["errors"])

    # Step 3: Clean dataset
        cleaned_df = self.cleaner.clean(df)

    # Step 4: Calculate verified business metrics
        total_investment = float(cleaned_df["Cost"].sum())

        total_st_sales = float(
            cleaned_df["Attributed Sales ST"].sum()
        )

        total_lt_sales = float(
            cleaned_df["Attributed Sales LT"].sum()
        )

        total_revenue = float(
            cleaned_df["Total Expected Sales"].sum()
        )

        if total_investment <= 0:
            raise ValueError(
                "Total marketing investment must be greater than zero."
            )

    # Step 5: Calculate ROI using deterministic Python tool
        roi_result = calculate_roi.invoke({
            "investment": total_investment,
            "revenue": total_revenue,
        })

    # Step 6: Prepare business context for LLM
        business_context = f"""
        Dataset Information:
        Filename: {filename}
        Total Records: {len(cleaned_df)}

        Verified Marketing Metrics (synthetic test dataset):
        Total Investment: {total_investment}
        Attributed ST Sales: {total_st_sales}
        Attributed LT Sales: {total_lt_sales}
        Total Expected Sales: {total_revenue}

        Calculated LT ROI: {roi_result}%

        ROI was calculated using:
        (Total Expected Sales - Total Investment)
        / Total Investment * 100.

        Important:
        Total Expected Sales is a synthetic convenience
        measure in this sample workbook. Do not assume
        it represents the approved production revenue
        methodology.
        """


    # Step 7: Send prepared context to ROI agent
        agent_response = self.agent.run({
            "business_context": business_context,
            "user_question": user_question,
        })

    # Step 8: Return results
        return {
            "filename": filename,
            "total_records": len(cleaned_df),
            "total_investment": total_investment,
            "total_revenue": total_revenue,
            "roi_percentage": roi_result,
            "agent_response": agent_response,
        }


    