from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv() #load environment variables from .env file
#primary model#
gemini = init_chat_model (
    "gemini-3.5-flash",
    model_provider="google-genai"
)
#secondary model#
openai = init_chat_model (
    "gpt-5.5",
    model_provider="openai"
)

#tertiary model#
groq = init_chat_model (
    "qwen/qwen3.8-27b",
    model_provider="groq"
)

#configuration for the model#
model= gemini.with_fallbacks([openai, groq])
try:
    response = model.invoke("What is Python in 2 lines?")
    print(response.content[0]["text"])
except Exception as e:
    print(f"Error occurred: {e}")