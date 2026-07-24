# only for testing purposes

# from loader import BhagavadGitaLoader
# loader = BhagavadGitaLoader()
# df = loader.load_data()

# documents = loader.create_documents(df)

# print(f"Total verses loaded: {len(documents)}")

# print("\nFirst Document:\n")

# print(documents[0])

#----------------------------------------------------------------

# updating the above code

# from loader import BhagavadGitaLoader
# from embeddings import EmbeddingModel
# from vector_store import VectorStore


# def main():

#     # Step 1: Load Dataset
#     loader = BhagavadGitaLoader()
#     df = loader.load_data()

#     # Step 2: Convert to Documents
#     documents = loader.create_documents(df)

#     # Step 3: Load Embedding Model
#     embedding_model = EmbeddingModel()
#     embeddings = embedding_model.load_embeddings()

#     # Step 4: Create FAISS Vector Store
#     vector_store = VectorStore()
#     vector_store.create_vector_store(documents, embeddings)

#     print("✅ FAISS Vector Store Created Successfully!")


# if __name__ == "__main__":
#     main()


#----------------------------------------------------------------

# Again updating the above code


# from loader import BhagavadGitaLoader
# from embeddings import EmbeddingModel
# from vector_store import VectorStore
# from retriever import BhagavadGitaRetriever


# def main():

#     # Step 1: Load Dataset
#     loader = BhagavadGitaLoader()
#     df = loader.load_data()

#     # Step 2: Convert to Documents
#     documents = loader.create_documents(df)

#     # Step 3: Load Embedding Model
#     embedding_model = EmbeddingModel()
#     embeddings = embedding_model.load_embeddings()

#     # Step 4: Create FAISS Vector Store
#     vector_store = VectorStore()
#     vector_store.create_vector_store(documents, embeddings)

#     print("✅ FAISS Vector Store Created Successfully!")

#     # Step 5: Test Retriever
#     retriever = BhagavadGitaRetriever()

#     query = "How can I control my anger?"

#     results = retriever.retrieve(query)

#     print("\nTop Retrieved Verses:\n")

#     for i, doc in enumerate(results, start=1):

#         print(f"Result {i}")
#         print("-" * 50)
#         print(doc.page_content)
#         print("Metadata:", doc.metadata)
#         print()


# if __name__ == "__main__":
#     main()


#----------------------------------------------------------------

# Making this file code simple 
# Now we can remove all the indexing code from main.py
# transfer that code to build_index.py and just call the build_index


# from retriever import BhagavadGitaRetriever


# def main():

#     retriever = BhagavadGitaRetriever()

#     query = "How can I control my anger?"

#     results = retriever.retrieve(query)

#     print("\nTop Retrieved Verses:\n")

#     for i, doc in enumerate(results, start=1):

#         print(f"Result {i}")
#         print("-" * 50)
#         print(doc.page_content)
#         print("Metadata:", doc.metadata)
#         print()


# if __name__ == "__main__":
#     main()

# current main.py was only for testing the retriever.
# replace this code with the chatbot code so that we can test the chatbot functionality.



#----------------------------------------------------------------


from chatbot import BhagavadGitaChatbot


def main():

    chatbot = BhagavadGitaChatbot()

    print("=" * 60)
    print("🕉 Bhagavad Gita RAG Chatbot")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            print("\nGoodbye!")
            break

        answer = chatbot.ask(question)

        print("\nAnswer:\n")
        print(answer)


if __name__ == "__main__":
    main()