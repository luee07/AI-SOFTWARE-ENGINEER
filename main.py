from core.llm import llm

response = llm.invoke("Hello, how are you?")

print(response.content)