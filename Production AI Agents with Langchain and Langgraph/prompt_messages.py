from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

# prompt = ChatPromptTemplate.from_template("Tell me a {adjective} joke about {topic}.")

# #Format and message

# messages=prompt.format_messages(adjective="funny", topic="Maths")
# print(f'Formatted messages: {messages}')

# Multi Message template

# prompt=ChatPromptTemplate.from_messages(
#     [
#         ("system","You are a helpful assistant, to convert {input_language} to {output_language}."),
#         ("human","Translate the following text:{text}")       
        
#     ]
# )


# messages=prompt.format_messages(input_language="English", output_language="telugu", text="Hello, have you been to this place before?")

# model=ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)

# response=model.invoke(messages)
# print(f'Response: {response.content}')

from langchain_core.prompts import FewShotChatMessagePromptTemplate

examples= [{"input":"Happy","Output":"Sad"},
           {"input":"Sad","Output":"Happy"},
           {"input":"Angry","Output":"Peaceful"}
           ]

example_prompt=ChatPromptTemplate.from_messages([("human","{input}"),("ai","{Output}")])

few_shot_prompt = FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=example_prompt
)
model=ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)
response=model.invoke(few_shot_prompt.format_messages(input="Excited"))
print(f'Response: {response.content}')

# Reusable Prompt Templates

system_prompt=ChatPromptTemplate.from_messages([{("system","You are a {role}")}])
user_prompt=ChatPromptTemplate.from_messages([("human","{question}")])
#Combine
full_prompt=system_prompt + user_prompt

fin =full_prompt.format_messages(role="helpful assistant", question="What is the capital of France?")