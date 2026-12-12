import streamlit as st
from html import escape
import hashlib
import uuid

# Frontend calls the backend for chat and document processing.
from backend.chat import get_response
from backend.database import init_db, load_chats, save_chat, delete_chat
from backend.document import load_and_split_file
from backend.vectorstore import add_documents


# Original pastel SVG clipart used throughout the interface.
BRAIN_CLIPART = """
<svg viewBox="0 0 80 80" role="img" aria-label="MindVault brain illustration"
     xmlns="http://www.w3.org/2000/svg">
  <path d="M39 13c-8-9-23-3-23 9-10 4-12 18-4 25-4 11 5 22 16 20 5 9 18 8 22 0V17c-3-3-7-4-11-4Z"
        fill="#F7A6CE" stroke="#493B55" stroke-width="2.4" stroke-linejoin="round"/>
  <path d="M41 13c8-9 23-3 23 9 10 4 12 18 4 25 4 11-5 22-16 20-5 9-18 8-22 0V17c3-3 7-4 11-4Z"
        fill="#D9B8F7" stroke="#493B55" stroke-width="2.4" stroke-linejoin="round"/>
  <path d="M40 15v49M23 24c7-2 11 4 9 10m-18 9c7-3 12 1 13 7m-3 11c6-5 12-2 14 3m20-40c-7-2-11 4-9 10m18 9c-7-3-12 1-13 7m3 11c-6-5-12-2-14 3"
        fill="none" stroke="#8F5E9F" stroke-width="2.3" stroke-linecap="round"/>
  <path d="m11 10 2 5 5 2-5 2-2 5-2-5-5-2 5-2 2-5Z" fill="#F4C85C"/>
  <path d="m68 7 1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5L68 7Z" fill="#A8CF65"/>
</svg>
"""

ASSISTANT_CLIPART = """
<svg viewBox="0 0 64 64" role="img" aria-label="Little book illustration"
     xmlns="http://www.w3.org/2000/svg">
  <path d="M8 18c9-4 17-2 24 4v31c-7-6-15-8-24-4V18Z"
        fill="#FFD6E8" stroke="#493B55" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M56 18c-9-4-17-2-24 4v31c7-6 15-8 24-4V18Z"
        fill="#D9C3FA" stroke="#493B55" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M32 22v31M14 27c5-1 9 0 13 3m-13 4c5-1 9 0 13 3m23-10c-5-1-9 0-13 3m13 4c-5-1-9 0-13 3"
        fill="none" stroke="#9C79B4" stroke-width="1.8" stroke-linecap="round"/>
  <path d="m47 5 2.2 5.5 5.5 2.2-5.5 2.2-2.2 5.5-2.2-5.5-5.5-2.2 5.5-2.2L47 5Z"
        fill="#F3C75B"/>
</svg>
"""

USER_CLIPART = """
<svg viewBox="0 0 64 64" role="img" aria-label="Flower illustration"
     xmlns="http://www.w3.org/2000/svg">
  <path d="M32 35c-2 8-2 14 0 22" fill="none" stroke="#668C56"
        stroke-width="3" stroke-linecap="round"/>
  <path d="M31 47c-8-7-13-5-16-3 4 8 10 10 16 7"
        fill="#B9D985" stroke="#668C56" stroke-width="1.8" stroke-linejoin="round"/>
  <g fill="#F48DBB" stroke="#A95783" stroke-width="1.5">
    <ellipse cx="32" cy="15" rx="7" ry="11"/>
    <ellipse cx="32" cy="15" rx="7" ry="11" transform="rotate(72 32 25)"/>
    <ellipse cx="32" cy="15" rx="7" ry="11" transform="rotate(144 32 25)"/>
    <ellipse cx="32" cy="15" rx="7" ry="11" transform="rotate(216 32 25)"/>
    <ellipse cx="32" cy="15" rx="7" ry="11" transform="rotate(288 32 25)"/>
  </g>
  <circle cx="32" cy="25" r="7" fill="#FFD96E" stroke="#A97839" stroke-width="1.5"/>
  <circle cx="29.5" cy="24" r="1" fill="#493B55"/>
  <circle cx="34.5" cy="24" r="1" fill="#493B55"/>
  <path d="M30 28q2 2 4 0" fill="none" stroke="#493B55"
        stroke-width="1.2" stroke-linecap="round"/>
</svg>
"""


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MindVault",
    page_icon="M",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. SESSION STATE
# ==========================================

init_db()

if "chats" not in st.session_state:
    st.session_state.chats = load_chats()
    st.session_state.active_chat = (
        list(st.session_state.chats.keys())[-1]
        if st.session_state.chats
        else None
    )
    st.session_state.pending_prompt = None

# Track uploaded file contents during this Streamlit session so reruns
# do not add the same file's chunks to ChromaDB repeatedly.
if "processed_uploads" not in st.session_state:
    st.session_state.processed_uploads = {}


def create_new_chat():
    """Create a fresh conversation and make it active."""
    chat_id = f"chat_{uuid.uuid4().hex}"

    st.session_state.chats[chat_id] = {
        "title": "New chat",
        "messages": []
    }

    st.session_state.active_chat = chat_id
    save_chat(chat_id, st.session_state.chats[chat_id])


if not st.session_state.chats:
    create_new_chat()


# ==========================================
# 3. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400..900;1,400..900&display=swap');

:root {
    --ink: #30283B;
    --muted: #786D83;
    --pink: #F47EBA;
    --pink-light: #FFD2E5;
    --purple: #C6A4F5;
    --purple-light: #F1E7FF;
    --lime: #DDF68B;
    --yellow: #FFDFA3;
    --peach: #FFC9A8;
    --page: #F8F6FC;
    --white: #FFFFFF;
    --border: #E9DFF2;
}

html, body {
    font-family: "Playfair Display", serif;
}

.stApp, [data-testid="stAppViewContainer"] {
    background: var(--page);
    color: var(--ink);
}

.block-container {
    max-width: 1240px;
    padding-top: 1.15rem;
    padding-bottom: 2rem;
}

#MainMenu, footer { visibility: hidden; }

header[data-testid="stHeader"] { background: var(--page); }

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 0 0 3px 0;
}
.brand-lockup svg { width: 39px; height: 39px; flex: 0 0 39px; }
.brand-lockup span {
    color: var(--ink);
    font-size: 25px;
    line-height: 1;
    font-weight: 850;
    letter-spacing: -0.8px;
}

.chat-avatar {
    width: 42px;
    height: 42px;
    min-width: 42px;
    padding: 3px;
    border-radius: 14px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    box-shadow: 0 3px 9px #49345F12;
}
.chat-avatar svg { width: 100%; height: 100%; display: block; }
.chat-row.assistant .chat-avatar {
    background: #F1E5FF;
    border: 1px solid #DCC7F3;
}
.chat-row.user .chat-avatar {
    background: #FFF0C9;
    border: 1px solid #F2DDA5;
}

h1, h2, h3, h4, p, label { color: var(--ink); }
h1 { font-weight: 800 !important; letter-spacing: -1.2px; }
[data-testid="stCaptionContainer"] { color: var(--muted); }

/* Sidebar layout: fixed to the viewport, with compact spacing. */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--border);
    height: 100dvh !important;
    overflow: hidden !important;
}
section[data-testid="stSidebar"] > div {
    background: #FFFFFF;
    height: 100dvh !important;
    overflow: hidden !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    height: 100dvh !important;
    max-height: 100dvh !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
}
section[data-testid="stSidebar"] .block-container {
    min-height: 100%;
    padding-top: 0.8rem !important;
    padding-bottom: 0.5rem !important;
    gap: 0.45rem !important;
}
section[data-testid="stSidebar"] h1 {
    font-size: 1.5rem;
    color: var(--ink) !important;
}
section[data-testid="stSidebar"] h3 {
    font-size: 0.95rem;
    color: #554663 !important;
    margin-top: 0.45rem;
    margin-bottom: 0.35rem;
}
section[data-testid="stSidebar"] hr { border-color: var(--border); margin: 0.55rem 0; }
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { font-size: 0.78rem; }
section[data-testid="stSidebar"] .stButton button {
    text-align: left;
    min-height: 36px !important;
    padding-top: 0.25rem !important;
    padding-bottom: 0.25rem !important;
    font-size: 0.85rem !important;
}

/* Buttons */
.stButton button {
    border-radius: 15px;
    min-height: 46px;
    font-weight: 650;
    background: #FFFFFF;
    color: #51435E;
    border: 1px solid var(--border);
    transition: all 0.18s ease;
}
.stButton button:hover {
    border-color: var(--purple);
    background: var(--purple-light);
    color: var(--ink);
    transform: translateY(-1px);
}
.st-key-new_chat_button button {
    background: var(--pink) !important;
    color: #FFFFFF !important;
    border: 2px solid var(--pink) !important;
    border-radius: 15px !important;
    min-height: 43px !important;
    font-weight: 800 !important;
    box-shadow: 0 5px 14px #F47EBA35;
}
.st-key-new_chat_button button:hover {
    background: #E85DA5 !important;
    border-color: #E85DA5 !important;
    color: #FFFFFF !important;
}

.backend-note {
    background: #F1E7FF;
    border: 1px solid #DCC7F3;
    border-radius: 13px;
    padding: 8px 10px;
    color: #554663;
    font-size: 12px;
    line-height: 1.45;
}

[data-testid="stFileUploader"] {
    background: #F6F0FF;
    border: 1px solid #E4D5F5;
    border-radius: 16px;
    padding: 7px;
}

[data-testid="stFileUploader"] section {
    padding: 0.35rem !important;
}

.welcome-card {
    background:
        radial-gradient(circle at 92% 12%, #FFD2E5 0, #FFD2E5 9%, transparent 9.5%),
        radial-gradient(circle at 97% 88%, #DDF68B 0, #DDF68B 8%, transparent 8.5%),
        linear-gradient(115deg, #FFFFFF 0%, #FFF8FC 52%, #F4ECFF 100%);
    border: 1px solid #EADCF4;
    border-radius: 25px;
    padding: 26px 34px;
    margin: 8px 0 18px 0;
    box-shadow: 0 8px 25px #49345F0D;
}
.welcome-label {
    color: #9565C5;
    font-size: 12px;
    font-weight: 850;
    letter-spacing: 2px;
    margin-bottom: 10px;
}
.welcome-heading {
    color: var(--ink);
    font-size: clamp(27px, 3vw, 37px);
    font-weight: 850;
    line-height: 1.16;
    letter-spacing: -1.1px;
    margin-bottom: 10px;
}
.welcome-description {
    color: #756B80;
    font-size: 15px;
    line-height: 1.55;
    max-width: 850px;
}
.prompt-heading {
    font-size: 1.12rem;
    font-weight: 750;
    color: var(--ink);
    margin: 8px 0 10px 0;
}

.st-key-suggestion_0 button { background: #DDF68B !important; }
.st-key-suggestion_1 button { background: #C6A4F5 !important; }
.st-key-suggestion_2 button { background: #FFBBD8 !important; }
.st-key-suggestion_3 button { background: #FFDFA3 !important; }
.st-key-suggestion_0 button,
.st-key-suggestion_1 button,
.st-key-suggestion_2 button,
.st-key-suggestion_3 button {
    color: #30283B !important;
    border: 1px solid #FFFFFF !important;
    min-height: 58px !important;
    font-weight: 750 !important;
    border-radius: 17px !important;
    box-shadow: 0 4px 12px #49345F0C;
}
.st-key-suggestion_0 button:hover,
.st-key-suggestion_1 button:hover,
.st-key-suggestion_2 button:hover,
.st-key-suggestion_3 button:hover {
    filter: brightness(0.97);
    transform: translateY(-2px);
}

.chat-row {
    display: flex;
    align-items: flex-end;
    width: 100%;
    margin: 18px 0;
    gap: 10px;
}
.chat-row.user { justify-content: flex-end; }
.chat-row.assistant { justify-content: flex-start; }
.chat-bubble {
    max-width: 78%;
    padding: 15px 20px;
    border-radius: 21px;
    color: #30283B;
    font-size: 15px;
    line-height: 1.7;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    box-shadow: 0 5px 15px #49345F0D;
}
.chat-row.user .chat-bubble {
    background: #DDF68B;
    border: 1px solid #C5E85C;
    border-bottom-right-radius: 6px;
}
.chat-row.assistant .chat-bubble {
    background: #FFD2E5;
    border: 1px solid #FFB6D4;
    border-bottom-left-radius: 6px;
}
.assistant-content {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 9px;
    max-width: 78%;
    min-width: 0;
}
.assistant-content .chat-bubble {
    max-width: 100%;
}
.source-bubble {
    background: #DCEEFF;
    border: 1px solid #BBD9F5;
    border-radius: 16px;
    border-bottom-left-radius: 5px;
    padding: 12px 17px;
    color: #315D87;
    font-size: 13px;
    line-height: 1.6;
    max-width: 100%;
    overflow-wrap: anywhere;
    box-shadow: 0 4px 12px #315D8710;
}
.source-heading {
    font-weight: 750;
    margin-bottom: 5px;
    color: #315D87;
}
.source-item {
    margin-top: 4px;
}

[data-testid="stChatInput"] {
    background: #FFFFFF;
    border: 2px solid #D9C4F2;
    border-radius: 18px;
    box-shadow: 0 5px 20px #49345F12;
}
[data-testid="stChatInput"]:focus-within {
    border-color: var(--pink);
    box-shadow: 0 5px 20px #F47EBA25;
}
[data-testid="stChatInput"] textarea { color: var(--ink) !important; }

.sidebar-footer {
    color: #95899F;
    font-size: 11px;
    line-height: 1.55;
}

@media (min-width: 768px) {
    [data-testid="stAppViewContainer"]:has(.welcome-card) {
        height: 100dvh;
        overflow: hidden;
    }
    [data-testid="stAppViewContainer"]:has(.welcome-card)
    [data-testid="stMain"] {
        height: calc(100dvh - 1px);
        overflow: hidden;
    }
    [data-testid="stAppViewContainer"]:has(.welcome-card)
    [data-testid="stMain"] > div {
        height: 100%;
        overflow: hidden;
    }
    [data-testid="stAppViewContainer"]:has(.welcome-card)
    .main .block-container {
        height: calc(100dvh - 5.2rem);
        max-height: calc(100dvh - 5.2rem);
        overflow: hidden;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding-top: 0.4rem;
        padding-bottom: 0.4rem;
    }
    [data-testid="stAppViewContainer"]:has(.welcome-card) .welcome-card {
        padding: 22px 30px;
        margin: 5px 0 12px 0;
    }
    [data-testid="stAppViewContainer"]:has(.welcome-card) .welcome-heading {
        font-size: clamp(27px, 2.5vw, 35px);
    }
    [data-testid="stAppViewContainer"]:has(.welcome-card) .stButton button {
        min-height: 54px !important;
    }
}

@media (max-width: 767px) {
    .block-container { padding-top: 1rem; padding-bottom: 5rem; }
    .welcome-card { padding: 21px; }
    .welcome-heading { font-size: 28px; }
    .chat-bubble { max-width: 88%; }
    .assistant-content { max-width: 88%; }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. SIDEBAR
# ==========================================


# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:
    st.html(f"""
    <div class="brand-lockup">
        {BRAIN_CLIPART}
        <span>MindVault</span>
    </div>
    """)

    st.caption("YOUR LITTLE KNOWLEDGE SPACE")
    st.divider()

    if st.button(
        "＋  New chat",
        key="new_chat_button",
        use_container_width=True
    ):
        create_new_chat()
        st.rerun()

    st.markdown("### Recent chats")

    for chat_id, chat in reversed(list(st.session_state.chats.items())):
        col1, col2 = st.columns([0.82, 0.18])

        label = chat["title"]

        if chat_id == st.session_state.active_chat:
            label = "♥  " + label

        with col1:
            if st.button(
                label,
                key=f"select_{chat_id}",
                use_container_width=True
            ):
                st.session_state.active_chat = chat_id
                st.rerun()

        with col2:
            if st.button(
                "🗑️",
                key=f"delete_{chat_id}",
                help="Delete this chat",
                use_container_width=True
            ):
                del st.session_state.chats[chat_id]
                delete_chat(chat_id)

                if st.session_state.active_chat == chat_id:
                    remaining = list(st.session_state.chats.keys())
                    st.session_state.active_chat = (
                        remaining[-1] if remaining else None
                    )

                if not st.session_state.chats:
                    create_new_chat()

                st.rerun()

    st.divider()

    st.markdown("### Your library")
    st.caption("Keep your important documents together.")

    uploaded_files = st.file_uploader(
        "Upload documents",
        type=["pdf", "txt", "md", "docx"],
        accept_multiple_files=True,
        key="mindvault_unique_library_upload_2026"
    )

    
if uploaded_files:
    # Track files already encountered in this upload selection.
    seen_uploads = set()

    for uploaded_file in uploaded_files:
        file_bytes = uploaded_file.getvalue()

        file_hash = hashlib.sha256(file_bytes).hexdigest()
        upload_key = f"{uploaded_file.name}:{file_hash}"

        # Skip the same file if it appears twice in the uploader.
        if upload_key in seen_uploads:
            continue

        seen_uploads.add(upload_key)

        if upload_key not in st.session_state.processed_uploads:
            try:
                with st.spinner(f"Adding {uploaded_file.name}..."):
                    chunks = load_and_split_file(uploaded_file)

                    if not chunks:
                        st.warning(
                            f"No readable text found in {uploaded_file.name}."
                        )
                    else:
                        chunk_count = add_documents(chunks)

                        st.session_state.processed_uploads[upload_key] = chunk_count

                        st.success(
                            f"Added {uploaded_file.name} ({chunk_count} chunks)"
                        )

            except Exception as error:
                st.error(f"Couldn't process {uploaded_file.name}.")
                st.caption(str(error))

        else:
            st.caption(
                f"✓ {uploaded_file.name} · "
                f"{st.session_state.processed_uploads[upload_key]} chunks stored"
            )


    st.markdown(
        '<div class="backend-note">Local AI · Ollama<br>'
        'Your chats and document processing run on your computer.</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("""
    <div class="sidebar-footer">
        <b>MindVault</b><br>
        A little space for all your big ideas.<br>
        Think · Discover · Remember
    </div>
    """, unsafe_allow_html=True)



# ==========================================
# 5. GET ACTIVE CONVERSATION
# ==========================================

active_chat_id = st.session_state.active_chat
current_chat = st.session_state.chats[active_chat_id]
is_empty = len(current_chat["messages"]) == 0


# ==========================================
# 6. PAGE HEADING
# ==========================================

if is_empty:
    st.caption("YOUR PERSONAL KNOWLEDGE SPACE")
    st.title("Hello, welcome to MindVault")
    st.caption("A little space to think, learn and discover.")
else:
    st.caption("YOUR PERSONAL KNOWLEDGE SPACE")
    st.title(current_chat["title"])


# ==========================================
# 7. HOMEPAGE / EMPTY STATE
# ==========================================

if is_empty:
    st.html("""
    <div class="welcome-card">
        <div class="welcome-label">THINK · DISCOVER · REMEMBER</div>
        <div class="welcome-heading">
            Your knowledge,<br>one conversation away.
        </div>
        <div class="welcome-description">
            Ask questions, explore ideas and find
            insights in your own documents.
            Everything you need, in one happy little space.
        </div>
    </div>
    """)

    st.markdown(
        '<div class="prompt-heading">What would you like to do today?</div>',
        unsafe_allow_html=True
    )

    suggestions = [
        "Explain a difficult concept simply",
        "Help me research a topic",
        "Summarize my study notes",
        "Find connections between ideas"
    ]

    col1, col2 = st.columns(2)
    for index, suggestion in enumerate(suggestions):
        target_column = col1 if index % 2 == 0 else col2
        with target_column:
            if st.button(
                f"  {suggestion}",
                key=f"suggestion_{index}",
                use_container_width=True
            ):
                st.session_state.pending_prompt = suggestion
                st.rerun()



# ==========================================
# 8. DISPLAY CONVERSATION
# ==========================================

else:
    for message in current_chat["messages"]:
        role = message["role"]
        content = escape(message["content"])

        if role == "user":
            user_html = (
                f'<div class="chat-row user">'
                f'<div class="chat-bubble">{content}</div>'
                f'<div class="chat-avatar">{USER_CLIPART}</div>'
                f'</div>'
            )

            st.markdown(user_html, unsafe_allow_html=True)

        else:
            sources = message.get("sources", [])
            source_items = ""

            for source in sources:
                file_name = escape(str(source.get("file", "Unknown file")))
                page = source.get("page")

                if page is not None:
                    source_text = (
                        f'{file_name}, page {escape(str(page))}'
                    )
                else:
                    source_text = file_name

                source_items += (
                    f'<div class="source-item">• {source_text}</div>'
                )

            source_html = ""

            if sources:
                source_html = (
                    '<div class="source-bubble">'
                    '<div class="source-heading">Sources</div>'
                    f'{source_items}'
                    '</div>'
                )

            assistant_html = (
                f'<div class="chat-row assistant">'
                f'<div class="chat-avatar">{ASSISTANT_CLIPART}</div>'
                f'<div class="assistant-content">'
                f'<div class="chat-bubble">{content}</div>'
                f'{source_html}'
                f'</div>'
                f'</div>'
            )

            st.markdown(assistant_html, unsafe_allow_html=True)



# ==========================================
# 9. CHAT INPUT
# ==========================================

prompt = st.chat_input("Ask MindVault anything...")

if st.session_state.pending_prompt is not None:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None


# ==========================================
# 10. HANDLE USER MESSAGE
# ==========================================

if prompt:
    current_chat["messages"].append({
        "role": "user",
        "content": prompt
    })

    # Render the user's message before the model call so it stays visible
    # while Streamlit displays the thinking indicator.
    st.markdown(f"""
    <div class="chat-row user">
        <div class="chat-bubble">{escape(prompt)}</div>
        <div class="chat-avatar">{USER_CLIPART}</div>
    </div>
    """, unsafe_allow_html=True)

    if current_chat["title"] == "New chat":
        current_chat["title"] = (
            prompt[:32] + ("..." if len(prompt) > 32 else "")
        )

    save_chat(active_chat_id, current_chat)

    try:
        # The latest prompt is already in the stored UI history.
        # Pass only earlier messages because get_response adds this prompt.
        chat_history = current_chat["messages"][:-1]

        with st.spinner("MindVault is thinking..."):
            result = get_response(prompt, chat_history)

    except Exception as error:
        st.error(
            "MindVault couldn't generate a response. Check that Ollama is running "
            "and that llama3.2:3b is installed."
        )
        st.caption(str(error))

    else:
        current_chat["messages"].append({
            "role": "assistant",
            "content": result["answer"],
            "sources": result.get("sources", [])
        })
        save_chat(active_chat_id, current_chat)

    st.rerun()
