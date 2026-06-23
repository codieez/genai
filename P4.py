from gensim.models import Word2Vec
data=[
    ["natural","disaster","flood","earthquake","tsunami"],
    ["earthquake","damage","buildings","tsunami"],
    ["flood","rain","water","loss"],
    ["cyclone","storm","wind","destruction"]
]
model=Word2Vec(sentences=data, vector_size=50 , min_count=1)
original = "write an essay on natural disaster"
similar = [w for w , s in model.wv.most_similar("disaster",topn=3)]
enriched = original+" including "+",".join(similar)
def generate(text):
  return text + ". Natural disaster can damage life and property."\
  "Examples are earthquake , cyclone , flood"

res1=generate(original)
res2=generate(enriched)
print("Original output: \n", res1)
print("\nEnriched output\n", res2)
print("\nword_count:", len(res1.split()),"vs", len(res2.split()))