from app.agents.base_agent import BaseAgent
from app.core.llm import llm
from app.tools.roi_tools import calculate_roi
from app.agents.prompts import prompt
from langchain_core.messages import ToolMessage
import json

class ROIAnalysisAgent(BaseAgent):

    def __init__(self):
        self.llm = llm
        self.tools = [calculate_roi]
        self.prompt = prompt

        # Make ROI tool available to the LLM
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    def run(self, input_data):

        # Step 1: Connect prompt with tool-enabled LLM
        # chain = self.prompt | self.llm_with_tools/
        prompt_messages = self.prompt.invoke(input_data).to_messages()


        # Step 2: Ask the LLM to process the request
        # response = chain.invoke(input_data)
        response = self.llm_with_tools.invoke(prompt_messages)

        # Step 3: Check whether LLM requested a tool
        if not response.tool_calls:
            return response.content

        tool_messages = []

        # Step 4: Execute requested tools
        for tool_call in response.tool_calls:

            selected_tool = next(
                (
                    tool for tool in self.tools
                    if tool.name == tool_call["name"]
                ),
                None
            )

            if selected_tool is None:
                raise ValueError(
                    f"Unknown tool: {tool_call['name']}"
                )

            result = selected_tool.invoke(tool_call["args"])

            # Step 5: Prepare tool result for LLM
            tool_messages.append(
                ToolMessage(
                    # content=str(result),
                    content=json.dumps(result),
                    tool_call_id=tool_call["id"]
                )
            )

        # Step 6: Send tool results back to LLM
        # final_response = self.llm_with_tools.invoke(
        #     [
        #         response,
        #         *tool_messages
        #     ]
        # )

        final_response = self.llm_with_tools.invoke(
            [
                *prompt_messages,
                response,
                *tool_messages
            ]
        )

        # Step 7: Return final natural-language response
        return final_response.content


