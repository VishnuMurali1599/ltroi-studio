from app.agents.roi_agent import ROIAnalysisAgent

agent = ROIAnalysisAgent()

result = agent.run({
    "business_context": """
    Marketing investment: ₹10 lakh.
    Generated revenue: ₹25 lakh.
    """,
    "user_question": """
    Calculate my ROI and explain the result.
    """
})

print(result)