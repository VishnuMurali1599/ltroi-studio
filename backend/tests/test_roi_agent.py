from app.agents.roi_agent import ROIAnalysisAgent

# agent = ROIAnalysisAgent()

# result = agent.run({
#     "business_context": """
#     Marketing investment: ₹10 lakh.
#     Generated revenue: ₹25 lakh.
#     """,
#     "user_question": """
#     Calculate my ROI and explain the result.
#     """
# })

# print(result)


agent = ROIAnalysisAgent()

input_data = {
    "business_context": """
    Marketing investment: 1000000
    Generated revenue: 2500000
    Currency: Not specified
    """,
    "user_question": "Calculate the marketing ROI and explain the result."
}

result = agent.run(input_data)

print(result)