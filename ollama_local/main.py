from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from constants import LLM_MODEL
from vector import retriever

model = OllamaLLM(model=LLM_MODEL, reasoning=False, temperature=0.3)

template = """
You are expert in answering questions about a pizza restruant

Here are some of the reviews: {reviews}

Here is the questions to the answer: {question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print(f"{'-'*60}\n")
    question = input("Ask you question (q to quit)")
    print(f"{'-'*60}\n")
    if question == 'q':
        break
    reviews = retriever.invoke(question)
    result = chain.invoke({
        "reviews": reviews,
        "question": question
        })
    print(result)
