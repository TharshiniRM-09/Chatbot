
import streamlit as st

import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Load Streamlit Cloud secrets before importing agent.py
try:
    for key in ["GROQ_API_KEY", "TAVILY_API_KEY"]:
        if key in st.secrets:
            os.environ[key] = st.secrets[key]
except Exception:
    pass

import asyncio
import uuid
from agent import search_result


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Groq AI Assistant",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* ================= GLOBAL ================= */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #FFFFFF !important;
    color: #202123 !important;
}

header[data-testid="stHeader"] {
    background: #FFFFFF !important;
}

.block-container {
    padding-top: 12px !important;
    padding-bottom: 100px !important;
    max-width: 1100px;
}


/* ================= SIDEBAR ================= */

[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E5E7EB;
}

[data-testid="stSidebar"] > div:first-child {
    background: #FFFFFF !important;
}

[data-testid="stSidebar"] .block-container {
    padding: 12px 14px 55px 14px !important;
}

/* Sidebar brand */

.sidebar-brand {
    color: #202123 !important;
    font-size: 23px;
    font-weight: 700;
    letter-spacing: -0.7px;
    margin: 0 0 22px 0;
    padding: 0;
}

/* Sidebar buttons */

[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    min-height: 43px;
    background: transparent !important;
    color: #202123 !important;
    border: 1px solid transparent !important;
    border-radius: 9px !important;
    box-shadow: none !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 8px 12px !important;
    font-size: 15px !important;
    font-weight: 450 !important;
}

/* Button text */

[data-testid="stSidebar"] .stButton > button p {
    color: #202123 !important;
    font-size: 15px !important;
}

/* New chat button */

[data-testid="stSidebar"] .stButton > button:hover {
    background: #F0F0F0 !important;
    border-color: #F0F0F0 !important;
}

/* Chat history heading */

.history-heading {
    color: #555B63 !important;
    font-size: 13px;
    font-weight: 650;
    margin-top: 20px;
    margin-bottom: 10px;
    letter-spacing: 0.2px;
}

/* History buttons */

[data-testid="stSidebar"] div.stButton > button {
    margin-bottom: 3px;
}

/* Sidebar divider */

[data-testid="stSidebar"] hr {
    border-color: #E5E7EB !important;
    margin: 14px 0 !important;
}

/* Sidebar footer */

.sidebar-footer {
    position: fixed;
    bottom: 15px;
    left: 20px;
    background: #FFFFFF;
    color: #626873;
    font-size: 12px;
    z-index: 10;
}


/* ================= SIDEBAR TOGGLE ================= */

[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapsedControl"] button {
    background: #F0F0F0 !important;
    border: 1px solid #D1D5DB !important;
    color: #202123 !important;
    opacity: 1 !important;
}

[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarCollapsedControl"] svg {
    color: #202123 !important;
    stroke: #202123 !important;
}


/* ================= MAIN WELCOME SCREEN ================= */

.welcome-container {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    min-height: 55vh;
    text-align: center;
    padding: 20px;
}

.welcome-container h1 {
    color: #202123 !important;
    font-size: 30px;
    font-weight: 600;
    margin-bottom: 10px;
}

.welcome-container p {
    color: #555B63 !important;
    font-size: 15px;
}


/* ================= CHAT MESSAGES ================= */

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    color: #202123 !important;
    border: none !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #202123 !important;
}

/* Code inside responses */

[data-testid="stChatMessage"] pre {
    background: #F5F5F5 !important;
    color: #202123 !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
}


/* ================= CHAT INPUT ================= */

[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
[data-testid="stChatInputContainer"] {
    background: #FFFFFF !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 24px !important;
    box-shadow: none !important;
    padding: 5px 10px !important;
}

[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] div[data-baseweb="textarea"],
[data-testid="stChatInput"] div[data-baseweb="textarea"] > div {
    background: #FFFFFF !important;
    border: none !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    color: #202123 !important;
    border: none !important;
    box-shadow: none !important;
    font-size: 15px !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #737982 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    background: #F0F0F0 !important;
    color: #202123 !important;
    border: none !important;
    border-radius: 50% !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] button:hover {
    background: #E5E7EB !important;
}


/* ================= REMOVE UNNECESSARY TOP SPACE ================= */

[data-testid="stMain"] .block-container > div:first-child {
    margin-top: 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "conversations" not in st.session_state:
    st.session_state.conversations = {}

if "active_chat" not in st.session_state:

    chat_id = str(uuid.uuid4())

    st.session_state.conversations[chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.active_chat = chat_id


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    # BRAND AT TOP

    st.markdown(
        '<div class="sidebar-brand">Groq AI Assistant</div>',
        unsafe_allow_html=True
    )

    # NEW CHAT

    if st.button("+  New chat", use_container_width=True):

        chat_id = str(uuid.uuid4())

        st.session_state.conversations[chat_id] = {
            "title": "New Chat",
            "messages": []
        }

        st.session_state.active_chat = chat_id

        st.rerun()

    st.divider()

    # CHAT HISTORY

    st.markdown(
        '<div class="history-heading">Recents</div>',
        unsafe_allow_html=True
    )

    chat_ids = list(st.session_state.conversations.keys())

    for chat_id in reversed(chat_ids):

        chat = st.session_state.conversations[chat_id]

        if not chat["messages"]:
            continue

        if st.button(
            chat["title"],
            key=f"history_{chat_id}",
            use_container_width=True
        ):

            st.session_state.active_chat = chat_id
            st.rerun()

    # FOOTER

    st.markdown(
        '<div class="sidebar-footer">Powered by Groq AI</div>',
        unsafe_allow_html=True
    )


# ==================================================
# ACTIVE CHAT
# ==================================================

active_chat = st.session_state.active_chat

chat_data = st.session_state.conversations[active_chat]


# ==================================================
# WELCOME SCREEN
# ==================================================

if not chat_data["messages"]:

    st.markdown("""
    <div class="welcome-container">
        <h1>Ready when you are.</h1>
        <p>Ask Groq AI anything to get started.</p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# DISPLAY MESSAGES
# ==================================================

for message in chat_data["messages"]:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# ==================================================
# CHAT INPUT
# ==================================================

user_input = st.chat_input("Message your assistant...")


# ==================================================
# PROCESS USER QUESTION
# ==================================================

if user_input and user_input.strip():

    user_input = user_input.strip()

    # SAVE USER MESSAGE

    chat_data["messages"].append({
        "role": "user",
        "content": user_input
    })

    # GENERATE CHAT TITLE

    if chat_data["title"] == "New Chat":
        chat_data["title"] = user_input[:30]

    # DISPLAY USER MESSAGE

    with st.chat_message("user"):
        st.write(user_input)

    # GENERATE ASSISTANT RESPONSE

    with st.chat_message("assistant"):

        with st.spinner("Searching for an answer..."):

            try:

                result = asyncio.run(search_result(user_input))

                if result is None:
                    result = "I couldn't find a response. Please try again."

                st.write(result)

            except Exception as e:

                result = f"Something went wrong: {str(e)}"

                st.error(result)

    # SAVE ASSISTANT RESPONSE

    chat_data["messages"].append({
        "role": "assistant",
        "content": result
    })

    st.rerun()
