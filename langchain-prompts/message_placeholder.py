from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder



# chat template
# A placeholder is a special marker in the chat template that will be replaced with dynamic content at runtime
# In this example, 'chat_history' is a placeholder that will be filled with the conversation history
# The 'query' placeholder will be filled with the user's current query at runtime
# This allows the chat template to dynamically incorporate both the conversation history and the user's query into the final prompt
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []
# load chat history
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history':chat_history, 'query':'Where is my refund'})

print(prompt)