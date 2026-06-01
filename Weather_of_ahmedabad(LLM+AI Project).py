from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

import os

load_dotenv()


llm=ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)


prompt = ChatPromptTemplate.from_messages(
    {
      ("system","You are a helpful assisstant."),
      ("user","Tell me weather of {city}")
    }
)
    

chain= prompt | llm 
response=chain.invoke(
    {
        "city":"Ahmedabad"
    }
)


print(response.content)





