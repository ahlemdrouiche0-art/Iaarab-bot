import streamlit as st
from google import genai

st.title("مُعرِب")
if "client" not in st.session_state:
        st.session_state.client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"],
        http_options={"api_version": "v1beta"})
client = st.session_state.client

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-flash-latest",
        config={"system_instruction":
            "أنت مدرّس نحو وإعراب. أعرب كل كلمة مع علامة إعرابها، "
            "واشرح القواعد بأمثلة، وإذا لم تكن متأكداً فقل ذلك."})

for m in st.session_state.chat.get_history():
    role = "user" if m.role == "user" else "assistant"
    st.chat_message(role).write(m.parts[0].text)

if q := st.chat_input("اكتب جملة أو سؤالاً"):
    st.chat_message("user").write(q)
    try:
        r = st.session_state.chat.send_message(q)
        st.chat_message("assistant").write(r.text)
    except Exception as e:
        st.error(str(e))
