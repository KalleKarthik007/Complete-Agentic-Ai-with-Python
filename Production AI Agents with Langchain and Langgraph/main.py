from dotenv import load_dotenv

load_dotenv() # This will import all the info from .env file to this file.

from importlib.metadata import version

print("langgraph:", version("langgraph"))
print("langchain-core:", version("langchain-core"))
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

print(f'langchain-openai: {version("langchain-openai")}')
print(f'langchain-anthropic: {version("langchain-anthropic")}')
print(f'langgraph: {version("langgraph")}')


def main():
    
    # Testing OpenAI LLM
    
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    response=llm.invoke("say, 'setup complete!' in one word")
    print(f'OpenAI Response: {response}')
   
    
    # Testing Anthropic LLM
    
    llm = ChatAnthropic(model_name="claude-sonnet", temperature=0)
    response_anthropic=llm.invoke("say, 'setup complete!' in one word")
    print(f'Anthropic Response: {response}')
    
    print("Setup complete! You can now run the Langgraph UI with 'python -m langgraph.ui' and start building your AI agents.")
    
if __name__=="__main__":
    main()