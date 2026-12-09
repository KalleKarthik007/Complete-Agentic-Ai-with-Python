"""
Prompt Templates and Messages in Langchain V.1
"""

from langchain_core.prompts import (ChatPromptTemplate,
    FewShotChatMessagePromptTemplate,
    MessagesPlaceholder,
    HumanMessagePromptTemplate,
    AIMessagePromptTemplate,
    SystemMessagePromptTemplate)
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
load_dotenv() 
model=ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)

def demo_basic_templates():
    # Basic Prompt Template
    prompt = ChatPromptTemplate.from_template("Translate {text} to {language}")
    messages=prompt.format_messages(text="Hello, how are you?", language="Spanish")
    print(f'Formatted messages: {messages}')
    
    # Multi Message template
    multi=ChatPromptTemplate.from_messages(
        [
            ("system","You are {role}, be concise."),
            ("human","Translate the following text:{text} to {language}")       
            
        ]
    )
    messages=multi.format_messages(text="Hello, Good Morning?", language="Spanish", role="translator")
    print(f'Formatted messages: {messages}')
 
def demo_message_types():
        # Message Types
    msg=[(SystemMessage(content="You are a math tutor.")),
            (HumanMessage(content="What is 5*5?")),
            (AIMessage(content="25")),
            (HumanMessage(content="add if I add 10?"))   ]        
    
    
    response=model.invoke(msg)
    print(f'Response: {response.content}')

def demo_messages_placeholder():
    prompt=ChatPromptTemplate.from_messages([("system","You are a helpful assistant)"),
                                             MessagesPlaceholder(variable_name="history"),
                                             ("human","{question}")])
    
    history=[HumanMessage(content="My name is Karthik"),
             AIMessage(content="Nice to meet you, Karthik.")]
        
    message = prompt.format_messages(history=history, question="What is my name?")
    
    # chain=prompt | model
    # message=chain.invoke({"history":history, "question":"What is my name?"})
    # Here, we can use either chain or prompt to format the messages. 
    # The chain will take care of passing the formatted messages to the model and getting the response. 
    # The prompt will only format the messages, and we will have to pass them to the model separately.
    print('With history placeholder:')   
    for msg in message:
        print(f'{type(msg).__name__}: {msg.content[:50]}...')
    response=model.invoke(message)
    print(f'Response: {response.content}')

def demo_few_shot_prompt():
    examples= [{"input":"Happy","Output":"Sad"},
               {"input":"Sad","Output":"Happy"},
               {"input":"Angry","Output":"Peaceful"}
               ]

    example_prompt=ChatPromptTemplate.from_messages([("human","{input}"),("ai","{Output}")])

    few_shot_prompt = FewShotChatMessagePromptTemplate(
        examples=examples,
        example_prompt=example_prompt
    )
    
    message=few_shot_prompt.format_messages(input="Excited")
    response=model.invoke(message)
    print(f'Response: {response.content}')
    

def demo_prompt_composition():
    system_prompt=ChatPromptTemplate.from_messages([("system","You are a {role}")])
    user_prompt=ChatPromptTemplate.from_messages([("human","{question}")])
    #Combine
    full_prompt=system_prompt + user_prompt
    
    message =full_prompt.format_messages(role="Wellness coach", question="What is the maximum amount of sugar intake for healthy male adult?")
    response=model.invoke(message)
    print(f'Response: {response.content[:100]}')

if __name__ == "__main__":
    print("=" *50)
    print("Demo1: Basic Prompt Templates")
    print("=" *50)
    demo_basic_templates()
    
    print('\n' +"=" *50)
    print("Demo1: Message types")
    print("=" *50)
    demo_message_types()
    print('\n' +"=" *50)
    print("Demo3: Message Placeholder")
    print("=" *50)
    demo_messages_placeholder()
    print('\n' +"=" *50)
    print("Demo4: Few-shot Prompt")
    print("=" *50)
    demo_few_shot_prompt()
    print('\n' +"=" *50)
    print("Demo5: Prompt Composition")
    print("=" *50)
    demo_prompt_composition()