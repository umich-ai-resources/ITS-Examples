"""List all models available on the LLM Gateway, grouped by provider."""
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

# Set the current working directory to the same directory as this file.
# This ensures the .env file is found regardless of where the script is run from.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables (API key, base URL) from the .env file.
if not load_dotenv(".env"):
    print("Unable to load .env file.", file=sys.stderr)
    sys.exit(1)

# Create the OpenAI client pointed at the LLM Gateway base URL.
client = OpenAI(
    api_key=os.environ['OPENAI_API_KEY'],
    base_url=os.environ['OPENAI_API_BASE'],
)

# Map the first part of a model ID (before the first hyphen) to the company
# that makes it, e.g. 'claude-opus-5-5' -> 'Anthropic'. Prefixes not listed
# here are shown as-is, title-cased.
PROVIDERS = {
    'gpt': 'OpenAI',
    'text': 'OpenAI',  # text-embedding-* models
    'claude': 'Anthropic',
    'gemini': 'Google',
    'deepseek': 'DeepSeek',
    'grok': 'xAI',
    'kimi': 'Moonshot AI',
}

# Fetch the full list of models available on the gateway.
models = client.models.list()

# Group models by provider.
groups = {}
for model in models.data:
    model_id = model.id
    if '-' in model_id:
        prefix = model_id.split('-', 1)[0].lstrip('@').lower()
        provider = PROVIDERS.get(prefix, prefix.title())
    else:
        provider = 'Other'
    groups.setdefault(provider, []).append(model_id)

# Print each provider and its models in alphabetical order.
for provider in sorted(groups):
    model_list = sorted(groups[provider])
    print(f"\n{provider} ({len(model_list)} models):")
    for model_id in model_list:
        print(f"  {model_id}")
