
import os
from openai import OpenAI

if not os.getenv("OPENAI_API_KEY"):
    print("API key not found. Please set your OPENAI_API_KEY environment variable.")
else:
    print("API key loaded successfully!")   
    client = OpenAI()






