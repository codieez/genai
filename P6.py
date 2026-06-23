!pip install transformers torch
from transformers import pipeline

sentiment_pipeline=pipeline("sentiment-analysis")
input_sentences=["The new phone I bought is absolutely amazing!",
    "Worst customer service ever. I'm never coming back.",
    "The experience was average, nothing special.",
    "Fast delivery and the packaging was perfect.",
    "The product broke within two days. Very disappointed."]
results = sentiment_pipeline(input_sentences)
print("sentiment analysis result \n")
for sentence, result in zip(input_sentences,results):
  print(f"input sentenses {input_sentences}")
  print(f"predicted  sentiment :{result['label']}, confidence socre : {result['score']:.2f}\n")