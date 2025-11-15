from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template = ChatPromptTemplate([
    ('system', 'You are a helfful customer support agent.'),
    MessagesPlaceholder(variable_name= 'ChatHistory'),
    ('human','{query}')
])

chat_history =[]

with open('langchain_prompts/ChatHistory.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

prompt = chat_template.invoke({'chat_history':chat_history, 'query' : 'Where is my Refund?'})

print(prompt)
