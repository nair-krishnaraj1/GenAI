from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import  BaseModel
import os

load_dotenv()
app=FastAPI()

llm=ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

class Exam(BaseModel):
    topic:str
    totalMarks:int
    questionType:str
    marksPerQuestion:int

@app.post("/questionpaperGenerator")
async def create_paper(Exo:Exam):
    prompt = ChatPromptTemplate.from_messages(
    {
      ("system","You are a question paper generator."),
      ("user","Generate a question paper on {questionType} , of marks {totalMarks} , questions on{topic} and marks per question {marksPerQuestion}")
    }
)
    

    chain= prompt | llm 
    response=chain.invoke(
        {
            "topic":Exo.topic,
            "totalMarks":Exo.totalMarks,
            "questionType":Exo.questionType,
            "marksPerQuestion":Exo.marksPerQuestion
        }
    )

    print("\n===================Question Paper====================\n")

    print(response.content)
    return{
        "topic":Exo.topic,
        "marks":Exo.totalMarks,
        "questionType":Exo.questionType,
        "marksperquestion":Exo.marksPerQuestion,
        "data": response.content
    }




