"""Example of using the Decisions API to get typed answers about a piece of text.

Instead of generating text, the Decisions API answers questions about your
input and returns numbers you can act on in code. There are three question types:
  - predicate: is a condition true?          -> probability from 0 to 1
  - choice:    which one of these options?   -> one of your options + confidence
  - score:     where on this scale?          -> position on your ordered levels

One request can ask many questions about the same input. This example asks all
three about a single help-desk message, e.g. to triage and route it.

Use Decisions when you need a yes/no, a category, or a rating. To extract
fields or get a written explanation in your own JSON shape, use structured
outputs instead (see python-structured.py).

Currently gpt-6-luna is the only model that supports the Decisions API.
Requires openai 3.26.0 or later.
"""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables (API key, base URL, model name) from the .env file
# next to this script, so it works no matter where you run it from.
if not load_dotenv(Path(__file__).with_name(".env")):
    print("Unable to load .env file.", file=sys.stderr)
    sys.exit(1)

# Create the OpenAI client pointed at the LLM Gateway base URL.
client = OpenAI(
    api_key=os.environ['OPENAI_API_KEY'],
    base_url=os.environ['OPENAI_API_BASE'],
)

# The input every question is asked about.
message = (
    "Hi, my financial aid still hasn't shown up on my student account and tuition is due Friday. "
    "Wolverine Access also keeps logging me out when I try to check. "
    "Can someone help before I get charged a late fee?"
)

# Levels for the score question, listed from lowest (index 0) to highest.
urgency_levels = [
    {"label": "Low", "description": "No deadline; can wait a week or more."},
    {"label": "Medium", "description": "Should be handled within a few days."},
    {"label": "High", "description": "A deadline or money is at stake within days."},
]

# Each question needs a unique 'name' so you can match it to its answer.
questions = [
    {
        # predicate: is a condition true?
        "type": "predicate",
        "name": "about_financial_aid",
        "instructions": "Is the student asking about financial aid, scholarships, or paying tuition?",
    },
    {
        # choice: pick exactly one option. Include an 'other' fallback for
        # messages that don't fit any of your categories.
        "type": "choice",
        "name": "office",
        "instructions": "Which office should handle this message first?",
        "choices": [
            {"value": "financial_aid", "description": "Aid awards, disbursements, scholarships."},
            {"value": "registrar", "description": "Enrollment, grades, transcripts."},
            {"value": "its_service_center", "description": "Logins, accounts, and other technology problems."},
            {"value": "housing", "description": "Residence halls and campus housing."},
            {"value": "other", "description": "Anything else."},
        ],
    },
    {
        # score: rate the input against ordered levels.
        "type": "score",
        "name": "urgency",
        "instructions": "How urgent is this message?",
        "levels": urgency_levels,
    },
]

# Ask all three questions in one request.
decision = client.decisions.create(
    model=os.environ['DECISIONS_MODEL'],
    input=message,
    questions=questions,
)

# Answers come back in the same order as the questions, each tagged with its
# question's name. Always check answer.type first: any question can come back
# as a 'refusal' instead of an answer, even when the others succeed.
for answer in decision.answers:
    if answer.type == "refusal":
        print(f"{answer.name}: refused (consider sending to a human for review)")

    elif answer.type == "predicate":
        # probability is the model's estimate (0 to 1) that the condition is true.
        # Pick a threshold that suits your application, e.g. act above 0.8.
        print(f"{answer.name}: probability {answer.probability:.2f}")

    elif answer.type == "choice":
        print(f"{answer.name}: {answer.choice} (confidence {answer.confidence:.2f})")

    elif answer.type == "score":
        # score is a probability-weighted average of the level indices, so it
        # can fall between levels (e.g. 1.7). Round it to find the closest level.
        closest = urgency_levels[round(answer.score)]["label"]
        print(f"{answer.name}: {answer.score:.2f} -> {closest} (confidence {answer.confidence:.2f})")

print("\nGO BLUE!")
