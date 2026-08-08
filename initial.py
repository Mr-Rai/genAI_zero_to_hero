from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="phi3:latest")

input_text = "The meaning of life is "
# response = llm.invoke(input_text)
# print(response)

for chunk in llm.stream(input_text):
    print(chunk, end="")