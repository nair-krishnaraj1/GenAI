
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.output_parsers import PydanticOutputParser
import os

load_dotenv()

app = FastAPI()

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)



class Project(BaseModel):
    project_title: str
    project_description: str
    project_domain: str
    project_type: str

class Ject(BaseModel):
    technology: list[str]
    sections: list[str]
    duration: str
    objectives: list[str]
    conclusion: str



class FinalResponse(BaseModel):
    project_title: str
    project_domain: str
    project_type: str
    project_description: str
    data: list[Ject]



parser = PydanticOutputParser(pydantic_object=FinalResponse)

@app.post("/projectdocumentGenerator")
async def create_paper(Pro: Project):

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system","You are a professional project document generator.Do not leave fields empty.{format}"
            ),

                ("user",
                    """
                Generate a complete project document.

                Project Title: {project_title}

                Project Domain: {project_domain}

                Project Type: {project_type}

                Project Description:
                {project_description}

                Generate:
                1. technologies
                2. sections
                3. duration
                4. objectives
                5. conclusion
                and also fill this 5 

                Do not leave fields empty.
                """
                )
        ]
    )

    chain = prompt | llm | parser

    response = chain.invoke(
        {
            "project_title": Pro.project_title,
            "project_domain": Pro.project_domain,
            "project_type": Pro.project_type,
            "project_description": Pro.project_description,
            "format": parser.get_format_instructions()
        }
    )


    print("\n================ PROJECT DOCUMENT ================\n")

    print(response)


    return {
        "project_title": Pro.project_title,
        "project_domain": Pro.project_domain,
        "project_type": Pro.project_type,
        "project_description": Pro.project_description,
        "Final_Response": response
    }

