import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser

from langchain_core.prompts import(
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    AIMessagePromptTemplate,
    ChatPromptTemplate
)
# css styling 
st.markdown("""
<style>
.chat-container {
  display: flex;
  flex-direction: column;
  padding: 20px;
  max-width: 600px;
  margin: auto;
}

.message {
  max-width: 80%;
  padding: 12px 16px;
  border-radius: 18px;
  margin: 6px 0;
  font-size: 15px;
  line-height: 1.4;
}

.user {
  background-color: #4f46e5;
  color: white;
  align-self: flex-end;
  border-bottom-right-radius: 0;
}

.bot {
  background-color: #e2e8f0;
  color: #000;
  align-self: flex-start;
  border-bottom-left-radius: 0;
}
</style>""",unsafe_allow_html=True)


st.title(" chatbot using deepseek")
st.caption("AI paired program with debugging power")
with st.sidebar:
    st.header("⚙️ Configuration")
    selected_model = st.selectbox(
        "Choose Model",
        ["deepseek-r1:7b", "deepseek-r1:3b"],
        index=0
    )

    show_thinking = st.checkbox("Show 'thinking...' message", value=True)
    
    st.divider()
    st.markdown("### Model Capabilities")
    st.markdown("""
    - 🐍 Python Expert
    - 🐞 Debugging Assistant
    - 📝 Code Documentation
    - 💡 Solution Design
    """)
    st.divider()
    st.markdown("Built with [Ollama](https://ollama.ai/) | [LangChain](https://python.langchain.com/)")

# initailte the engine
llm_engine=ChatOllama(
    model=selected_model,
    base_url="http://localhost:11434",

    temperature=0.3
)

# llm_engine=ChatOllama(
#     model=selected_model,
#     base_url="http://localhost:11432",

#     temperature=0.3

# )


system_prompt=SystemMessagePromptTemplate.from_template("""
You are an expret At coding assistant. provide cocise, correct sollution
with startegic print statemetns for debugging.Always respond in english""" )

if "selected_model" not in st.session_state:
    st.session_state.selected_model = "deepseek-r1:1.5b"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{"role": "ai", "content": "Hi! I'm DeepSeek. How can I help you code today? 💻"}]

# chat container
chat_container=st.container()

# display
with chat_container:
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# chat input and processing
user_query=st.chat_input("type your coding question here")
def generate_ai_responce(prompt_chain):
    processing_pipeline=prompt_chain | llm_engine | StrOutputParser()
    return processing_pipeline.invoke({})


def build_promt_chain():
    prompt_sequence=[system_prompt]
    for msg in st.session_state.chat_history:
        if msg["role"] =="user":
            prompt_sequence.append(HumanMessagePromptTemplate.from_template(msg["content"]))
        elif msg["role"]=="ai":
            prompt_sequence.append(AIMessagePromptTemplate.from_template(msg["content"]))
    return ChatPromptTemplate.from_messages(prompt_sequence)
    
if user_query:
    st.session_state.chat_history.append({"role":"user","content":user_query})

    if show_thinking:
        with st.spinner("processing..."):
            prompt_chain = build_promt_chain()
            ai_responce = generate_ai_responce(prompt_chain)
    else:
        prompt_chain = build_promt_chain()
        ai_responce = generate_ai_responce(prompt_chain)

    st.session_state.chat_history.append({"role":"ai","content":ai_responce})

    st.rerun()

    