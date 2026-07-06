import streamlit as st
from langchain_ollama import ChatOllama

# ---------------- Page Configuration ----------------

st.set_page_config(
    page_title="Orion AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Orion AI")
st.caption("Powered by Ollama • Llama 3")

# ---------------- Sidebar ----------------

with st.sidebar:

    st.header("⚙️ Settings")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- Load Model ----------------

@st.cache_resource
def load_model():

    llm = ChatOllama(
        model="llama3"
    )

    return llm

llm = load_model()

# ---------------- Chat History ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- User Input ----------------

question = st.chat_input("Ask me anything...")

if question:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Generate response
    with st.spinner("Thinking..."):

        response = llm.invoke(question)

        answer = response.content

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )