from agents import OpenAIChatCompletionsModel , RunConfig, AsyncOpenAI
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

USER_TYPE = os.getenv("USER_TYPE", "patient")

client = OpenAI()


gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

external_clinical = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


model = OpenAIChatCompletionsModel(
    model="gpt-4o",
    openai_client=client
)

config = RunConfig(
    model=model
)