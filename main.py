from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model="llama3.2")
template="""
you are an expert in answerinng questions about a pizza restaurant.
here are some relevant reviews:
here is the question to the answer: 
"""
prompt = ChatPromptTemplate(template)
chain = prompt | model
response = chain.invoke("what is the best pizza in town?")
print(response)