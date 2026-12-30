
import os
import streamlit as st

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.tools import tool
from langchain_core.vectorstores import InMemoryVectorStore

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


# --------------------------------
# 1. Load Environment Variables
# --------------------------------

load_dotenv()


# --------------------------------
# 2. Streamlit Page Configuration
# --------------------------------

st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📄",
    layout="wide"
)

st.title("📄 PDF RAG Chatbot")
st.write("Upload your PDFs and ask questions about their content.")


# --------------------------------
# 3. Initialize Session State
# --------------------------------

if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

if "agent" not in st.session_state:
    st.session_state.agent = None

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------
# 4. Initialize LLM
# --------------------------------

llm = ChatGroq(
    model="openai/gpt-oss-120b"
)


# --------------------------------
# 5. Create RAG Agent
# --------------------------------

def create_rag_agent(vector_db):

    @tool
    def retrieve_context(query: str) -> str:
        """
        Retrieve relevant information from uploaded PDF documents.
        Use this tool to find context before answering questions
        about the uploaded documents.
        """

        docs = vector_db.similarity_search(
            query=query,
            k=3
        )

        context = ""

        for doc in docs:
            context += doc.page_content + "\n\n"

        if not context:
            return "No relevant information found in the uploaded documents."

        return context

    system_prompt = """
    You are a helpful assistant that answers questions using uploaded PDFs.

    Instructions:
    1. Always use the retrieve_context tool for questions related to the PDFs.
    2. Answer using the retrieved information.
    3. If the answer is not available in the retrieved context,
       clearly say that you don't know.
    4. Give clear and understandable answers.
    """

    memory = InMemorySaver()

    agent = create_agent(
        model=llm,
        tools=[retrieve_context],
        system_prompt=system_prompt,
        checkpointer=memory
    )

    return agent


# --------------------------------
# 6. Process Uploaded Documents
# --------------------------------

def process_document(path):

    loader = PyPDFDirectoryLoader(path)

    docs = loader.load()

    if not docs:
        raise ValueError("No readable PDF content found.")

    # Split documents into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create vector database
    vector_db = InMemoryVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    # Store vector database
    st.session_state.vector_store = vector_db

    # Create agent using the vector database
    st.session_state.agent = create_rag_agent(vector_db)


# --------------------------------
# 7. Upload PDF Section
# --------------------------------

if not st.session_state.document_uploaded:

    uploaded_files = st.file_uploader(
        "Upload PDF Files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        with st.spinner("Processing your documents..."):

            path = "./doc_files/"

            os.makedirs(path, exist_ok=True)

            for file in uploaded_files:

                file_path = os.path.join(path, file.name)

                with open(file_path, "wb") as f:
                    f.write(file.getvalue())

            try:
                process_document(path)

                st.session_state.document_uploaded = True

                st.success("Documents processed successfully!")

                st.rerun()

            except Exception as e:
                st.error(f"Error processing documents: {e}")


# --------------------------------
# 8. Chat Interface
# --------------------------------

if st.session_state.document_uploaded and st.session_state.agent:

    st.success("Your PDFs are ready. Start asking questions!")

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    query = st.chat_input("Ask anything about your PDFs...")

    if query:

        # Display user message
        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        with st.chat_message("user"):
            st.markdown(query)

        # Generate assistant response
        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    response = st.session_state.agent.invoke(
                        {
                            "messages": [
                                {
                                    "role": "user",
                                    "content": query
                                }
                            ]
                        },
                        config={
                            "configurable": {
                                "thread_id": "1"
                            }
                        }
                    )

                    answer = response["messages"][-1].content

                    st.markdown(answer)

                    # Save assistant response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    st.error(f"Something went wrong: {e}")
                    
