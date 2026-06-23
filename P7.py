!pip install transformers==4.41.2 tokenizers==0.19.1 huggingface-hub==0.23.0 torch --no-cache-dir
from transformers import pipeline
summarizer=pipeline("summarization",model="t5-small") #text2text-generation
text ="""India is a country in South Asia known for its cultural diversity, large population, and rich history.
It has many languages, traditions, and festivals. India has made significant progress in science,
technology, agriculture, and education. It is one of the fastest growing economies in the world and
plays an important role in global affairs.
"""
print(summarizer(text)[0]['summary_text']) #summary = summarizer(text, max_length=40, min_length=15, do_sample=False)

#print("Original Text:\n", text)
#print("\nSummary:\n", summary[0]['summary_text'])