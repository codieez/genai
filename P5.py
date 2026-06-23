import gensim.downloader as api
from gensim.models import KeyedVectors
import random
model = api.load("glove-wiki-gigaword-100")

def genrate_similar_word(seed_word , topn=10):
  if seed_word in model :
    return [word for word , _ in model.most_similar(seed_word ,topn =topn)]
  else:
    return []

def create_paragraph(seed_word):
  similar_words= genrate_similar_word(seed_word , topn=10)
  if not similar_words:
    return f"no similar word to '{seed_word}' found."

  random.shuffle(similar_words)
  selected_words = similar_words[:5]
  paragraph=f"in world defined by {seed_word}"
  paragraph += f" people found themselves surrounded ny conects like {','.join(selected_words[:-1])} and {selected_words[-1]}"
  paragraph+= f"hese ideas shaped the way they thought, acted, and dreamed. Every step forward in their journey reflected the essence of '{seed_word}', "
  paragraph += f"bringing them closer to understanding the true meaning of {selected_words[0]}."

  return paragraph

seed ="freedom"
print(create_paragraph(seed))