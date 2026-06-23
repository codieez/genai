!pip install gensim matplotlib scikit-learn
import gensim.downloader as api
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

model=api.load("word2vec-google-news-300")
words=['computer','internet','software','hardware','keyboard','mouse','server','network','programming','database']
vectors=[model[word] for word in words]

pca=PCA(n_components=2)
reduced=pca.fit_transform(vectors)

input_word='computer'
similar_words=model.most_similar(input_word,topn=5)

print(f"top 5 similar words to{input_word} ")

for word,score in similar_words:
  print(f"{word}:{score:.4f}")

plt.figure(figsize=(14,15))
for i,word in enumerate(words):
  plt.scatter(reduced[i,0],reduced[i,1])
  plt.annotate(word,(reduced[i,0],reduced[i,1]))
plt.title("principal component anaysis")
plt.xlabel("pc1")
plt.ylabel("pc2")
plt.grid()
plt.show()