import streamlit as st
from chatbot.memory_agent import Chatbot


st.set_page_config(page_title="Chatbot", page_icon='🤖')
st.header("Chatbot with Memory - Demo!")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "AI", "content": "Hi, how can I help you today?"}]
    st.session_state.chatbot = Chatbot()

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content']) 

if prompt := st.chat_input("How is it going?"):
    with st.chat_message('user'):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    
    with st.chat_message("AI"):
        response = st.write_stream(st.session_state.chatbot.stream_chatbot(prompt))

    st.session_state.messages.append({"role": "AI", "content": f"{response}"})

