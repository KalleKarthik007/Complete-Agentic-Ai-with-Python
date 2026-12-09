import os
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model   
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import (ChatPromptTemplate,FewShotChatMessagePromptTemplate,MessagesPlaceholder,HumanMessagePromptTemplate,AIMessagePromptTemplate,SystemMessagePromptTemplate)
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)
# we can also write like llm=init_chat_model("gpt-4o-mini", temperature=0.7) and then use llm instead of model. The init_chat_model function is a wrapper around the ChatOpenAI and ChatAnthropic classes that allows you to easily switch between different chat models.
parser = StrOutputParser()

prompt = ChatPromptTemplate.from_messages([("human", "Write a poem about a {topic}.")])

chain = prompt | model | parser
response= chain.invoke({"topic": "childhood"})
print(type(response))

# JSON OUTPUT PARSER

from langchain_core.output_parsers import JsonOutputParser
json_parser = JsonOutputParser()
prompt=ChatPromptTemplate.from_messages([("human", "Return the JSON format data {description}")])
chain=prompt | model | json_parser
response=chain.invoke({"description": "A 32 year old man named Karthik living in Bangalore"})
print(f'JSON Response: {response}')

# Pydantic OUTPUT PARSER
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field

class Person(BaseModel):
    name: str
    age: int
    city: str
    occupation:str

pydantic_parser = PydanticOutputParser(pydantic_object=Person)
prompt = ChatPromptTemplate.from_template("Return the JSON format data for a person with the following description: {description}"
).partial(format_instructions=pydantic_parser.get_format_instructions())
chain = prompt | model | pydantic_parser
response = chain.invoke({"description": "A 32 year old man named Karthik living in Bangalore working as an AI Engineer"})
print(f'Pydantic Response: {response}')

# Structured Output Parser

from langchain_classic.output_parsers import StrOutputParser,ResponseSchema

response_schema=([
    
])




