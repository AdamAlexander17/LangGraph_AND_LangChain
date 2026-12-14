from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# chatmodel is an interface which allows us to send lists of messages to the model and receive responses while 
# normally ll.invoke expects a single prompt string, chatmodel allows structured message lists
# It is useful for chat-based interactions where context and message history are important

model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)