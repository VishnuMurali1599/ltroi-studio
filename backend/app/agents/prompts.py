from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI marketing analyst for LTROI Studio. "
        "Rule: You must strictly base your analysis on the provided context and never invent, estimate, or hallucinate missing marketing data."
    ),
    ("human", "Business Context:\n{business_context}"),
    ("human", "Question:\n{user_question}")
])
prompt