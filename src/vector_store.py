import faiss
import numpy as np

def create_vector_store(embeddings):

    embeddings = np.array(
        embeddings,
        dtype = "float32"
    )

    dimension = embeddings.shape[1]


    index = faiss.IndexFlatL2(dimension)


    index.add(embeddings)

    return index


if __name__ == "__main__":

    embeddings = np.array([
        [0.1,0.2,0.3],[0.4,0.5,0.6],[0.7,0.8,0.9]], dtype = "float32"
    )

    index = create_vector_store(embeddings)

    print("Total vectors stored:", index.ntotal)
    print("vector dimension", index.d)