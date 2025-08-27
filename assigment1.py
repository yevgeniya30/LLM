import os
from openai import OpenAI
import google.generativeai as genai
#import transformers
#import torch

from dotenv import load_dotenv
load_dotenv()  # Loads variables from .env into the current environment

import sys
print(sys.executable)
#torch.cuda.empty_cache()

def init_openai():
    if "OPENAI_API_KEY" not in os.environ:
        raise ValueError("OPENAI_API_KEY environment variable is not set.")
    return OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
openai_client = init_openai()

def init_gemini():
    if "GEMINI_API_KEY" not in os.environ:
        raise ValueError("GEMINI_API_KEY environment variable is not set.")
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
init_gemini()

def check_openai_settings():
    # Try listing available OpenAI models (show first 3)
    print("OpenAI models:", [m.id for m in openai_client.models.list().data[:3]])

def check_gemini_settings():
        # List first 3 Gemini models
        gemini_models = list(genai.list_models())
        print("Gemini models:", [m.name for m in gemini_models[:10]])

#check_openai_settings()
#check_gemini_settings()

def call_openai(prompt: str, model: str = "gpt-4o") -> str:
    """Send *prompt* to the OpenAI Chat Completion API and return the reply text."""
    response = openai_client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

#print(call_openai("Hello, how are you?"))

def call_gemini(prompt: str, model: str = "gemini-1.5-flash") -> str:
    """Send *prompt* to the Google Gemini API and return the reply text."""
    gemini_model = genai.GenerativeModel(model)
    response = gemini_model.generate_content(prompt)
    return response.text

#print(call_gemini("Hello, how are you?"))