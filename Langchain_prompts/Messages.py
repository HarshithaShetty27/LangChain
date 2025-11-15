from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm)

messages = [
    SystemMessage(content="You are a Helpful assistant."),
    HumanMessage(content="What is LangChain?"),
]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))

print(messages)

