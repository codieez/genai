pip install --upgrade sentence-transformers==2.7.0 transformers==4.41.2 huggingface-hub==0.23.0 pymupdf faiss-cpu scikit-learn numpy
import fitz
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

text = "".join(p.get_text() for p in fitz.open("ipc.txt"))

if not text.strip():
    print("No text extracted from PDF.")
    exit()

chunks = [text[i:i+1000] for i in range(0, len(text), 1000)]

if len(chunks) == 0:
    print("No chunks created from PDF text.")
    exit()

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, convert_to_numpy=True).astype("float32")

print("Embedding shape:", emb.shape)

idx = faiss.IndexFlatL2(emb.shape[1])
idx.add(emb)

print("IPC chatbot ready.")

while True:
    q = input("You: ")
    if q.lower() == "bye":
        print("Bot: Goodbye!");
        break

    qe = model.encode([q], convert_to_numpy=True).astype("float32")
    D, I = idx.search(qe, 1)

    sim = cosine_similarity(qe, [emb[I[0][0]]])[0][0]

    if sim > 0.3:#0.6
        print("Bot:", chunks[I[0][0]].strip())
    else:
        print("Bot: No relevant info found")