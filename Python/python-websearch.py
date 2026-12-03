"""Example of using the LLM Gateway with the web_search_preview tool.

The model can call the web search tool during a response to look up
current information. The result includes both the model's answer and
the sources it cited.
"""
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

# Set the current working directory to the same directory as this file.
# This ensures the .env file is found regardless of where the script is run from.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables (API key, base URL, model name) from the .env file.
if not load_dotenv(".env"):
    print("Unable to load .env file.", file=sys.stderr)
    sys.exit(1)

# Create the OpenAI client pointed at the LLM Gateway base URL.
client = OpenAI(
    api_key=os.environ['OPENAI_API_KEY'],
    base_url=os.environ['OPENAI_API_BASE'],
)

# Offer the model the web search tool. The model decides on its own whether
# it needs to search; for a question about "today" it almost always will.
response = client.responses.create(
    model=os.environ['MODEL'],
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
)

# response.output_text holds the model's final answer, written after any searches.
print(response.output_text)
