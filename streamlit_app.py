

import time

import streamlit as st

from rag import ask_question

st.set_page_config(
    page_title="Policy Assistant",
    # page_icon="🤖",
    # layout="wide"
)

st.title("Enterprise Policy Assistant")

st.markdown("Ask me anything about company HR policies, compliance, travel reimbursements, or benefits.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input(
    "Ask a policy question..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty() 
        display_text = ""


        with st.spinner("Searching..."):
            answer = ask_question(prompt)
        
        # placeholder.markdown(answer)
        for word in answer.split():

            display_text += word + " "
            placeholder.markdown(display_text)
            time.sleep(0.02)
            
        # st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )