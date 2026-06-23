!pip install gensim scipy
import gensim.downloader as api
from scipy.spatial.distance import cosine

print("load the model")
model=api.load("word2vec-google-news-300")
print("loaded")

vector=model['king']
print("first 10 dimensions of 'king' vector:")
print(vector[:10],"\n")

print("top 10 most similar words to 'king' ")
for word, similarity in model.most_similar('king'):
    print(f'{word}:{similarity:.4f}')

print()

result=model.most_similar(positive=['king','women'],negative=['man'],topn=1)
print("Analogy - 'king'-'man'+'women = ?")
print(f"result : {result[0][0]} (similarity : {result[0][1]:.4f})\n")

print("Analogy - 'paris' + 'italy' - 'france' ≈ ?")
for word,similarity in model.most_similar(
    positive=['paris','italy'],
    negative=['france']
):
    print(f"{word}: {similarity:.4f}")

print()


print("Analogy - 'walking' + 'swimming' - 'walk' ≈ ?")

for word, similarity in model.most_similar(
    positive=['walking', 'swimming'],
    negative=['walk']
):
    print(f"{word}: {similarity:.4f}")

print()

similarity=1-cosine(model['king'],model['woman'])
print(f"Cosine similarity between 'king' and 'queen': {similarity:.4f}")