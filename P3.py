pip install gensim matplotlib scikit-learn numpy
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE
import numpy as np
from gensim.models import Word2Vec

medical_corpus=[
    "The patient was diagnosed with diabetes and hypertension.",
    "MRI scans show abnormalities in the brain tissue.",
    "The treatment involves antibiotics and regular monitoring",
    "Symptoms include fatigue , fever , muscle pain.",
    "vaccine is effective against several infections.",
    "Doctors reccomend physical therapy for recovery.",
    "The clinical trial results are published in the journal.",
    "The surgeon performed a minimally invasive procedure.",
    "The prescription includes pain relievers and anti-inflammatory drugs.",
    "The diagnosis confirmed a rare genetic disorder."
]

processed_corpus = [sentence.lower().split() for sentence in medical_corpus]

model = Word2Vec(sentences = processed_corpus , vector_size=100, window=5,min_count=1, workers=4 , epochs =50)
words = list(model.wv.index_to_key)
embeddings = np.array([model.wv[word] for word in words])
tsne =TSNE(n_components=2 ,random_state=42 , perplexity=5)
tsne_result = tsne.fit_transform(embeddings)
plt.figure(figsize=(15,10))
plt.scatter(tsne_result[:,0],tsne_result[:,1],color='blue')
for i , word in enumerate(words):
  plt.text(tsne_result[i,0]+0.2,tsne_result[i,1]+0.2,word,fontsize=12)

plt.title("word embessing visualization")
plt.xlabel("Dimension 1")
plt.ylabel("Dimension 2")
plt.grid(True)
plt.show()

def find_similar_word(input_word,top_n=5):
  try:
    similar_words=model.wv.most_similar(input_word, topn=top_n)
    print(f'word similar to {input_word}')
    for word , similarity in similar_words:
      print(f"  {word} :({similarity:.2f})")
  except KeyError:
    print(f"'{input_word}' not found in vocabulary.")

find_similar_word("treatment")
find_similar_word("vaccine")