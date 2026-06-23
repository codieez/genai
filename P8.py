import os
os.environ["COHERE_API_KEY"]="NGXBaDLzKuPgv9uiXAGCC8TUBv95NkkQTNvvNbXC"
from langchain_core.prompts import ChatPromptTemplate , HumanMessagePromptTemplate
from langchain_cohere import ChatCohere

with open("climate.txt","r") as file:
  document=file.read()

template="""
You are an AI assiantant.
Read the following document and provide ooutput in this format:
Topic:
Key POints:
1.
2.
3.
Summary(2 lines):
Document:
{text}
"""
prompt=ChatPromptTemplate.from_messages(
    [
        HumanMessagePromptTemplate.from_template(template)
    ]
)
llm=ChatCohere(model="command-r-08-2024",temprature=0.5)
chain=prompt|llm
result =chain.invoke({"text":document})

print("generated output:\n")
print(result.content)