from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA

def create_qa_chain(vector_db):
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vector_db.as_retriever(search_kwargs={"k": 4}),
        return_source_documents=True
    )

    return qa_chain
