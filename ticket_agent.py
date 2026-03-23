import os
import json
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate


os.environ["OPENROUTER_API_KEY"] = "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"


#----------------------------------------------------------------------------------------------

@tool
def read_local_file(file_path: str) -> str:
