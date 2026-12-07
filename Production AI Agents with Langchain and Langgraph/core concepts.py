from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv() 

def demo_basic_chain():
    
    # Component 1: Create a template using LCEL
    
    prompt = ChatPromptTemplate.from_template("You are a helpful assistant. Answer in one sentence, {question}")
    
    model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)
    parser = StrOutputParser()
    
    # Compose with Pipe operator
    # The below is the basic chain that takes a question, passes it to the model, and then parses the output. using LCEL, we can create a chain that takes a question, passes it to the model, and then parses the output. The pipe operator allows us to compose these components together in a simple and intuitive way.
    chain = prompt | model | parser
    
    result = chain.invoke({"question": "What is the capital of France?"}) # invoke is used when you have one single input, and batch is used when you have multiple inputs. The invoke method takes a dictionary of inputs, where the keys are the names of the variables in the prompt template, and the values are the values to be passed to the model.
    print(f'Result is: {result}')
    
    # Expected output: "The capital of France is Paris."
    
    return chain

def demo_batch_chain():
    
    prompt = ChatPromptTemplate.from_template("You are a helpful assistant. Answer in one sentence, {question}")
    model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)
    parser = StrOutputParser()
    chain= prompt | model | parser
    results = chain.batch([{"question": "What is the capital of France?"}, {"question": "What is the capital of Germany?"}])
    # invoke is used when you have one single input, and batch is used when you have multiple inputs. The invoke method takes a dictionary of inputs, where the keys are the names of the variables in the prompt template, and the values are the values to be passed to the model.
    
    for i, result in enumerate(results):
        print(f'Result {i+1} is: {result}')
        

def demo_streaming_chain():
    
    prompt = ChatPromptTemplate.from_template("You are a helpful assistant. Tell me a story about {topic}")
    model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7, streaming=True)
    parser = StrOutputParser()
    chain= prompt | model | parser
    
    print('Streaming result:')
    
    for chunk in chain.stream({"topic": "Nature"}):
        print(chunk, end='', flush=True)
    print()  # for newline after streaming is done
    
    
if __name__ == "__main__":
    demo_streaming_chain()
    
