from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv() #load environment variables from .env file
model = init_chat_model (
    "gemini-3.5-flash",
    model_provider="google-genai"
)
response = model.invoke("what is aws in two lines?")
#print(response) #print the entire response object
print(response.content[0]["text"]) #print the text content of the response
#print(response.content[0]["type"]) #print the type of the response content
#init_chat_model() = Initializes an AI chat model.
#model.invoke() = Send input to the LLM and get the generated response.
#Note LangChain automatically reads the API key from environment variables through the provider integration.