"""Example of using the LLM Gateway through the LangChain framework.

LangChain's ChatOpenAI wraps the OpenAI-compatible API, making it easy to
swap in the LLM Gateway by providing the custom base_url.
"""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables (API key, base URL, model name) from the .env file
# next to this script, so it works no matter where you run it from.
if not load_dotenv(Path(__file__).with_name(".env")):
    print("Unable to load .env file.", file=sys.stderr)
    sys.exit(1)

# Configure the LangChain LLM wrapper to point at the LLM Gateway.
# base_url overrides the default OpenAI endpoint, routing requests to the gateway.
llm = ChatOpenAI(
    model_name=os.environ['MODEL'],
    api_key=os.environ['OPENAI_API_KEY'],
    base_url=os.environ['OPENAI_API_BASE'],
)

# Build the conversation using LangChain's tuple format: (role, content).
# 'system' sets the assistant behavior; 'human' is the user turn.
messages = [
    ("system", "You are a helpful assistant. Always say GO BLUE! at the end of your response."),
    ("human", "Explain step by step. Where is the University of Michigan?"),
]

# Invoke the model with the message list and capture the response.
response = llm.invoke(messages)

# Print the text content of the response.
print(response.content)
