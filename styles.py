import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, .stApp, [class*="st-"] { font-family: 'Inter', sans-serif; }

.stApp {
    background:
        radial-gradient(900px 500px at 8% -8%, rgba(99,102,241,.28), transparent 60%),
        radial-gradient(800px 450px at 100% 0%, rgba(20,184,166,.20), transparent 60%),
        #0b1020;
}

header[data-testid="stHeader"] { background: transparent; }
[data-testid="stDeployButton"], #MainMenu, footer { display: none !important; }
.block-container { max-width: 880px; padding-top: 2.2rem; padding-bottom: 3rem; }

[data-testid="stSidebar"] {
    background: #0d1427;
    border-right: 1px solid rgba(255,255,255,.06);
}

.hero { text-align: center; padding: 2.2rem 1rem 1.2rem; }
.hero .pill {
    display: inline-block; padding: .35rem .9rem; border-radius: 999px;
    background: rgba(99,102,241,.15); border: 1px solid rgba(99,102,241,.4);
    color: #c7d2fe; font-size: .8rem; font-weight: 600; letter-spacing: .02em;
}
.hero h1 {
    font-size: 2.8rem; font-weight: 800; line-height: 1.15; margin: 1rem 0 .6rem;
    background: linear-gradient(135deg, #a5b4fc 0%, #5eead4 100%);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.hero p { color: #9aa6c7; font-size: 1.1rem; max-width: 560px; margin: 0 auto; line-height: 1.6; }

.page-head { padding: .5rem 0 1rem; }
.page-head h1 {
    font-size: 2.2rem; font-weight: 800; margin: 0 0 .3rem;
    background: linear-gradient(135deg, #a5b4fc, #5eead4);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.page-head p { color: #9aa6c7; margin: 0; }

.section-title { font-size: 1.35rem; font-weight: 700; margin: 2rem 0 1rem; color: #e8ecf8; }

.steps { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; }
.card {
    background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.08);
    border-radius: 18px; padding: 1.3rem; transition: transform .2s, border-color .2s;
}
.card:hover { transform: translateY(-3px); border-color: rgba(99,102,241,.5); }
.card h3 { margin: .7rem 0 .35rem; font-size: 1.1rem; font-weight: 700; }
.card p { margin: 0; color: #9aa6c7; font-size: .95rem; line-height: 1.55; }
.step-num {
    width: 38px; height: 38px; border-radius: 12px; display: flex; align-items: center;
    justify-content: center; font-weight: 700; color: #fff;
    background: linear-gradient(135deg, #6366f1, #14b8a6);
}

.chips { display: flex; flex-wrap: wrap; gap: .6rem; }
.chips span {
    padding: .5rem 1rem; border-radius: 999px; font-size: .9rem;
    background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.1); color: #d6dcf0;
}

.footer-note { text-align: center; color: #6b7798; font-size: .85rem; margin-top: 2.5rem; }

.stButton > button, .stDownloadButton > button {
    border-radius: 12px; font-weight: 600; padding: .65rem 1.4rem;
    border: 1px solid rgba(255,255,255,.14); background: rgba(255,255,255,.05);
    transition: transform .15s, box-shadow .15s, border-color .15s;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-2px); border-color: rgba(99,102,241,.7);
    box-shadow: 0 8px 22px rgba(99,102,241,.25);
}
button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #6366f1, #14b8a6); border: none; color: #fff;
}
button[data-testid="stBaseButton-primary"]:hover { box-shadow: 0 10px 26px rgba(20,184,166,.35); }
button:disabled { opacity: .45 !important; transform: none !important; box-shadow: none !important; }

.stTabs [data-baseweb="tab-list"] { gap: .5rem; border-bottom: none; }
.stTabs [data-baseweb="tab"] {
    border-radius: 12px; padding: .5rem 1.1rem; background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.08);
}
.stTabs [aria-selected="true"] { background: rgba(99,102,241,.2); border-color: rgba(99,102,241,.6); }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }

[data-testid="stAudioInput"] {
    border-radius: 16px; border: 1px solid rgba(255,255,255,.1); background: rgba(255,255,255,.03);
}
[data-testid="stFileUploaderDropzone"] {
    border: 2px dashed rgba(99,102,241,.5); border-radius: 16px; background: rgba(99,102,241,.06);
}

textarea {
    border-radius: 14px !important; font-size: 1.02rem !important; line-height: 1.7 !important;
}
[data-testid="stTextAreaRootElement"], [data-baseweb="textarea"] { border-radius: 14px !important; }

[data-testid="stAlert"] { border-radius: 14px; }
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)