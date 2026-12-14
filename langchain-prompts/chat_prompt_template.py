from langchain_core.prompts import ChatPromptTemplate

# ChatPromptTemplate allows us to define structured chat prompts with roles like 'system' and 'human'
# It is useful for creating dynamic chat prompts where placeholders can be filled with specific values
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')
])

prompt = chat_template.invoke({'domain':'cricket','topic':'Dusra'})

print(prompt)