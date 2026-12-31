from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv() #load environment variables from .env file
model = init_chat_model (
    "qwen/qwen3.8-27b",
    model_provider="groq"
)
response = model.invoke("what is aws in two lines?")
#print(response) #print the entire response object
print(response.content) #print the content of the response