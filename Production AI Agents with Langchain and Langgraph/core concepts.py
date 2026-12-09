from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv() 

# def demo_basic_chain():
    
#     # Component 1: Create a template using LCEL
    
#     prompt = ChatPromptTemplate.from_template("You are a helpful assistant. Answer in one sentence, {question}")
    
#     model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)
#     parser = StrOutputParser()
    
#     # Compose with Pipe operator
#     # The below is the basic chain that takes a question, passes it to the model, and then parses the output. using LCEL, we can create a chain that takes a question, passes it to the model, and then parses the output. The pipe operator allows us to compose these components together in a simple and intuitive way.
#     chain = prompt | model | parser


    
#     result = chain.invoke({"question": "What is the capital of France?"}) # invoke is used when you have one single input, and batch is used when you have multiple inputs. The invoke method takes a dictionary of inputs, where the keys are the names of the variables in the prompt template, and the values are the values to be passed to the model.
#     print(f'Result is: {result}')
    
#     # Expected output: "The capital of France is Paris."
    
#     return chain

# def demo_batch_chain():
    
#     prompt = ChatPromptTemplate.from_template("You are a helpful assistant. Answer in one sentence, {question}")
#     model = ChatOpenAI(model_name="gpt-6-Luna", temperature=0.7)
#     parser = StrOutputParser()
#     chain= prompt | model | parser
#     results = chain.batch([{"question": "What is the capital of France?"}, {"question": "What is the capital of Germany?"}])
#     # invoke is used when you have one single input, and batch is used when you have multiple inputs. The invoke method takes a dictionary of inputs, where the keys are the names of the variables in the prompt template, and the values are the values to be passed to the model.
    
#     for i, result in enumerate(results):
#         print(f'Result {i+1} is: {result}')
        

# def demo_streaming_chain():
    
#     prompt = ChatPromptTemplate.from_template("You are a helpful assistant. Tell me a story about {topic}")
#     model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7, streaming=True)
#     parser = StrOutputParser()
#     chain= prompt | model | parser
    
#     print('Streaming result:')
    
#     for chunk in chain.stream({"topic": "Nature"}):
#         print(chunk, end='', flush=True)
#     print()  # for newline after streaming is done
    

# def exercise_first_chain():
#     prompt = ChatPromptTemplate.from_template("Return only the skills required to become: {product_name}, targeting audience is : {type_of_audience}")
#     model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)
#     parser = StrOutputParser()
#     chain= prompt | model | parser
#     result = chain.invoke({"product_name": "Gen AI", "type_of_audience": "Python developers"})
#     print(f'Result is: {result}')
    
# # Newer way to initialize a model using the init_chat_model function. 
# # This is a more flexible way to initialize a model, as it allows you to specify the model name and other parameters in a single function call.

# def new_way():
#     model = init_chat_model("gpt-4o-mini", temperature=0.7, max_tokens=1000,timeout=30,max_retries=3,streaming=False)
#     prompt = ChatPromptTemplate.from_template("{question}")
#     parser = StrOutputParser()
#     chain= prompt | model | parser
#     result = chain.invoke({"question": "What is the capital of France?"})
#     print(f'Result is: {result}')

# def demo_init_chat_model():
#     chat_model = init_chat_model(model="gpt-4o-mini", model_provider="openai", temperature=0.7, timeout=30, max_retries=3, streaming=False)
    
#     result = chat_model.invoke( "What is the capital of France? Answer in one sentence.")
#     print(f'Result is: {result.content}')
    
#     if os.getenv("ANTHROPIC_API_KEY"):
#         chat_model_anthropic = init_chat_model(model="claude-3", model_provider="anthropic", temperature=0.7, timeout=30, max_retries=3, streaming=False)
#         result_anthropic = chat_model_anthropic.invoke("What is the capital of France? Answer in one sentence.")
#         print(f'Anthropic Result is: {result_anthropic.content}')
    

# def demo_model_comparison():
#     chat_model_openai = init_chat_model(model="gpt-4o-mini", model_provider="openai", temperature=0.7, timeout=30, max_retries=3, streaming=False)
#     chat_model_anthropic = init_chat_model(model="claude-3", model_provider="anthropic", temperature=0.7, timeout=30, max_retries=3, streaming=False)
    
#     prompt = "What is the capital of France? Answer in one sentence."
    
#     result_openai = chat_model_openai.invoke(prompt)
#     result_anthropic = chat_model_anthropic.invoke(prompt)
    
#     print(f'OpenAI Result: {result_openai.content}')
#     print(f'Anthropic Result: {result_anthropic.content}')


def demo_message():
    chat_model = init_chat_model(model="gpt-4o-mini", model_provider="openai", temperature=0.7, timeout=30, max_retries=3, streaming=False)
    
    messages = [
        SystemMessage(content="You are a pirate, always answer in a pirate style."),
        HumanMessage(content="How is the weather today in banglore?")        
    ]
    # print("Using message Objects")
    # print(f'Messages:{messages[0]} | {messages[1]}')
    result = chat_model.invoke(messages)
    print(f'Result is: {result.content}')
    
    # Multi-turn conversation using message objects
    messages.append(result) # Append the model's response to the conversation
    print('Continuing the conversation...')
    messages.append(HumanMessage(content="How about tomorrow?"))
    
    print("\nUsing message Objects for multi-turn conversation")
    result=chat_model.invoke(messages)
    print(f'Result is: {result.content}')


# def exercise_multi_model():
    
#     def get_responses(question:str,model_names:list[str]) -> dict[str,str]:
#         responses = {}
#         for model in model_names:
#             chat_model = init_chat_model(model=model, model_provider="openai", temperature=0.7, timeout=30, max_retries=3, streaming=False)
#             result = chat_model.invoke(question)
#             responses[model] = result.content
#         return responses
    
#     for model,response in get_responses("What is AI? Answer in one sentence.", ["gpt-4o-mini", "gpt-4o"]).items():
#         print(f'Response from Model: {model} | Response: {response}\n')
        



# def exercise2_multi_models():
#     def get_responses(question:str,models:list[str]) -> dict[str,str]:
#         responses = {}
#         for model in models:
#             chat_model=init_chat_model(model=model, model_provider="openai", temperature=0.7, timeout=30, max_retries=3, streaming=False)
#             result=chat_model.invoke(question)
#             responses[model]=result.content
#         return responses
    
#     for model,response in get_responses("List skills required for GenAI engineer?", ["gpt-4o-mini", "gpt-4o"]).items():
#         print(f'Response from Model: {model} | Response: {response}\n')


if __name__ == "__main__":
    demo_message()
    
