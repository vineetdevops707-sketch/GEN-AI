Lang Chain :  It is open source frame work used to generate the generative AI application.



Lang chain helps to interact  with APIs and DB ETC.

It also helps to prompting and memory concept.

This is common method used in lang chan to call different models in framework.

init_chat_model

by using  init_chat_model() is function used to initialise different LLM models using common method

instaed of using different SDK'd we can simply use this framework to call maultipl LLM models



Baisc Syntax:

from langchain.chat_models

 import init_chat_model model =

 init_chat_model

( "model-name" "model-provider" = "provdername" }

 response = model.invoke("what is aws") print(response) 









