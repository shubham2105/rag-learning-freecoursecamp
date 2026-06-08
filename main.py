from dotenv import load_dotenv
load_dotenv()
from importlib.metadata import version
from langchain_mistralai import ChatMistralAI

core_version = version("langchain-core")
lg_version = version("langgraph")

print(f"langchain-core version:{core_version}")
print(f"langgraph version:{lg_version}")

def main():
    # Testing MistralAI
    llm = ChatMistralAI(model_name="mistral-medium-3-5", temperature=0)
    response = llm.invoke("Say 'setup complete!' in one word")
    print(f"Response from MistralAI:{response}")

main()
    
