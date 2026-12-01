import io
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from textblob import TextBlob

st.set_page_config(page_title="Análise de Sentimentos", layout="wide")

DEFAULT_HISTORY = [
    {"text": "This is an amazing product!", "sentiment": "Positivo", "score": 0.95},
    {"text": "I really hate this service.", "sentiment": "Negativo", "score": 0.91},
    {"text": "It's okay, nothing special.", "sentiment": "Neutro", "score": 0.52},
    {"text": "Great quality and fast delivery!", "sentiment": "Positivo", "score": 0.88},
    {"text": "Terrible experience, won't buy again.", "sentiment": "Negativo", "score": 0.93},
]

if "history" not in st.session_state:
    st.session_state.history = list(DEFAULT_HISTORY)

if "text_input" not in st.session_state:
    st.session_state.text_input = "This product is amazing and works really well!"

if "last_result" not in st.session_state:
    st.session_state.last_result = {
        "text": "This product is amazing and works really well!",
        "sentiment": "Positivo",
        "score": 0.92,
    }

if "page" not in st.session_state:
    st.session_state.page = "Início"

st.markdown(
    """
    <style>
    .stApp {
        background-color: #041633;
        color: #f1f5f9;
    }
    section[data-testid="stSidebar"] {
        background-color: #051b3e;
        border-right: 1px solid #163a70;
    }
    section[data-testid="stSidebar"] .stButton {
        margin-bottom: 8px;
    }
    section[data-testid="stSidebar"] .stButton > button,
    section[data-testid="stSidebar"] .stButton > button > div,
    section[data-testid="stSidebar"] .stButton > button [data-testid="stMarkdownContainer"],
    section[data-testid="stSidebar"] .stButton > button p {
        width: 100% !important;
        text-align: left !important;
        justify-content: flex-start !important;
    }
    section[data-testid="stSidebar"] .stButton > button {
        min-height: 44px;
        background-color: transparent !important;
        color: #f8fafc !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 14px !important;
        display: flex !important;
        align-items: center !important;
        white-space: nowrap !important;
        font-size: 0.96rem !important;
        font-weight: 500 !important;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background-color: rgba(37, 99, 235, 0.28) !important;
        color: #ffffff !important;
    }
    section[data-testid="stSidebar"] div[class*="st-key-nav_active_"] > button {
        background-color: #0b57d0 !important;
        color: #ffffff !important;
        font-weight: 600 !important;
    }

    /* Texto da caixa branca em preto */
    div[data-testid="stTextArea"] textarea {
        background-color: #ffffff !important;
        color: #000000 !important;
        caret-color: #000000 !important;
        border-radius: 8px;
    }
    div[data-testid="stTextArea"] textarea::placeholder {
        color: #475569 !important;
    }

    /* Cards azuis por trás de cada bloco */
    div[class*="st-key-card_"] {
        background-color: #07224d;
        border: 1px solid #194382;
        border-radius: 12px;
        padding: 18px 22px 24px 22px;
        margin-bottom: 18px;
    }
    div[class*="st-key-card_result"] {
        padding-bottom: 34px !important;
    }
    .result-bottom-spacer {
        height: 18px;
    }

    .metric-pos, .metric-neg, .metric-neu, .metric-conf {
        min-height: 112px;
        border-radius: 10px;
        padding: 18px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .metric-pos {
        background-color: #093b33;
        border: 1px solid #15806d;
    }
    .metric-neg {
        background-color: #3b111c;
        border: 1px solid #9f2543;
    }
    .metric-neu {
        background-color: #382e0b;
        border: 1px solid #a18217;
    }
    .metric-conf {
        background-color: #082c5c;
        border: 1px solid #1d579e;
    }

    .badge {
        padding: 3px 12px;
        border-radius: 6px;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .badge-Positivo, .badge-Positive { background-color: #16a34a; color: #fff; }
    .badge-Negativo, .badge-Negative { background-color: #dc2626; color: #fff; }
    .badge-Neutro, .badge-Neutral   { background-color: #eab308; color: #111827; }

    .sample-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 8px 4px;
        border-bottom: 1px solid rgba(148, 163, 184, 0.14);
        gap: 12px;
    }
    .sample-row:last-child { border-bottom: none; }

    /* Botões Analisar e Limpar com fundo amarelo */
    .stApp [class*="st-key-btn_analyze"] button,
    .stApp [class*="st-key-btn_clear"] button,
    .stApp [class*="st-key-btn_analyze"] [data-testid="stBaseButton-secondary"],
    .stApp [class*="st-key-btn_clear"] [data-testid="stBaseButton-secondary"] {
        background-color: #facc15 !important;
        background: #facc15 !important;
        color: #0f172a !important;
        font-weight: 700 !important;
        border: 1px solid #eab308 !important;
        border-radius: 8px !important;
        height: 42px !important;
    }

    .stApp [class*="st-key-btn_analyze"] button:hover,
    .stApp [class*="st-key-btn_clear"] button:hover {
        background-color: #eab308 !important;
        background: #eab308 !important;
        color: #0f172a !important;
    }

    /* Garante que o texto interno do botão também fique escuro */
    .stApp [class*="st-key-btn_analyze"] button *,
    .stApp [class*="st-key-btn_clear"] button * {
        color: #0f172a !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def clear_text_box():
    st.session_state.text_input = ""


def normalize_sentiment(label: str) -> str:
    mapping = {
        "Positive": "Positivo",
        "Negative": "Negativo",
        "Neutral": "Neutro",
        "Positivo": "Positivo",
        "Negativo": "Negativo",
        "Neutro": "Neutro",
    }
    return mapping.get(label, "Neutro")


def get_sentiment(text: str) -> tuple[str, float]:
    polarity = float(TextBlob(text).sentiment.polarity)
    if polarity > 0.05:
        return "Positivo", polarity
    if polarity < -0.05:
        return "Negativo", polarity
    return "Neutro", polarity


def donut_chart(pos: int, neg: int, neu: int):
    fig, ax = plt.subplots(figsize=(3.2, 3.2))
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("none")

    vals = [pos, neg, neu] if (pos + neg + neu) > 0 else [1]
    cols = ["#22c55e", "#ef4444", "#eab308"] if (pos + neg + neu) > 0 else ["#334155"]

    ax.pie(
        vals,
        colors=cols,
        startangle=90,
        counterclock=False,
        wedgeprops=dict(width=0.36, edgecolor="#07224d", linewidth=2),
    )
    ax.text(0, 0.08, "100%", ha="center", va="center", color="#fff", fontsize=15, fontweight="bold")
    ax.text(0, -0.18, "Total", ha="center", va="center", color="#94a3b8", fontsize=9.5)
    ax.set(aspect="equal")
    return fig


with st.sidebar:
    menu_items = [
        ("Início", "🏠  Início"),
        ("Analisar Texto", "📝  Analisar Texto"),
        ("Histórico", "🕒  Histórico"),
        ("Configurações", "⚙️  Configurações"),
    ]
    for page_key, label in menu_items:
        active = st.session_state.page == page_key
        key_name = f"nav_active_{page_key}" if active else f"nav_{page_key}"
        if st.button(label, key=key_name, use_container_width=True):
            st.session_state.page = page_key
            st.rerun()

page = st.session_state.page

if page in ("Início", "Analisar Texto"):
    with st.container(key="card_input"):
        st.markdown("## 🧠 Analise o sentimento do texto!")
        text = st.text_area(
            "Digite seu texto aqui...",
            key="text_input",
            height=105,
            max_chars=500,
            label_visibility="collapsed",
        )
        st.caption(f"{len(text)}/500")

        col_btn_analyze, col_btn_clear = st.columns([3, 1])
        with col_btn_analyze:
            analyze_clicked = st.button("🔍  Analisar", key="btn_analyze", use_container_width=True)
        with col_btn_clear:
            st.button("🗑️  Limpar", key="btn_clear", use_container_width=True,  on_click=clear_text_box,)

        if analyze_clicked and text.strip():
            sentiment, polarity = get_sentiment(text.strip())
            score = round(min(0.99, max(0.50, abs(polarity) or 0.50)), 2)
            item = {"text": text.strip(), "sentiment": sentiment, "score": score}
            st.session_state.last_result = item
            # Último que entra fica em primeiro no histórico
            st.session_state.history.insert(0, item)

    res = st.session_state.last_result
    sentiment = normalize_sentiment(res["sentiment"])
    score = float(res["score"])

    with st.container(key="card_result"):
        st.markdown("### Resultado")
        c1, c2 = st.columns(2)
        box_cls = {"Positivo": "metric-pos", "Negativo": "metric-neg", "Neutro": "metric-neu"}[sentiment]
        emoji = {"Positivo": "😊", "Negativo": "😠", "Neutro": "😐"}[sentiment]

        with c1:
            st.markdown(
                f"""
                <div class="{box_cls}">
                    <div style="display:flex; align-items:center; gap:14px;">
                        <span style="font-size:2.1rem; line-height:1;">{emoji}</span>
                        <div>
                            <div style="font-size:0.85rem; color:#cbd5e1; margin-bottom:2px;">Sentimento</div>
                            <div style="font-size:1.45rem; font-weight:700; color:#fff; line-height:1.2;">{sentiment}</div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with c2:
            pct = int(score * 100)
            st.markdown(
                f"""
                <div class="metric-conf">
                    <div style="display:flex; align-items:center; gap:12px; margin-bottom:12px;">
                        <span style="font-size:1.5rem; line-height:1;">🎯</span>
                        <div>
                            <div style="font-size:0.85rem; color:#cbd5e1; margin-bottom:2px;">Confiança</div>
                            <div style="font-size:1.45rem; font-weight:700; color:#fff; line-height:1.2;">{score:.2f}</div>
                        </div>
                    </div>
                    <div style="background:#0f172a; border-radius:999px; height:8px; overflow:hidden;">
                        <div style="width:{pct}%; height:100%; background:linear-gradient(90deg, #22c55e, #eab308);"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown('<div class="result-bottom-spacer"></div>', unsafe_allow_html=True)

    normalized_sentiments = [normalize_sentiment(r["sentiment"]) for r in st.session_state.history]
    total = len(normalized_sentiments)
    pos = int(round(normalized_sentiments.count("Positivo") / total * 100)) if total else 0
    neg = int(round(normalized_sentiments.count("Negativo") / total * 100)) if total else 0
    neu = max(0, 100 - pos - neg) if total else 0

    with st.container(key="card_dist"):
        st.markdown("### Distribuição de Sentimentos")
        g_col, l_col = st.columns([1.1, 1.2])
        with g_col:
            fig = donut_chart(pos, neg, neu)
            buf = io.BytesIO()
            fig.savefig(buf, format="png", transparent=True, dpi=300, bbox_inches="tight")
            buf.seek(0)
            st.image(buf)
            plt.close(fig)
        with l_col:
            st.markdown(
                f"""
                <div style="padding-top:26px;">
                    <div style="display:flex; justify-content:space-between; margin-bottom:14px;">
                        <span>🟢 &nbsp; Positivo</span><strong>{pos}%</strong>
                    </div>
                    <div style="display:flex; justify-content:space-between; margin-bottom:14px;">
                        <span>🔴 &nbsp; Negativo</span><strong>{neg}%</strong>
                    </div>
                    <div style="display:flex; justify-content:space-between;">
                        <span>🟡 &nbsp; Neutro</span><strong>{neu}%</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with st.container(key="card_samples"):
        st.markdown("### Exemplos Analisados")
        # history[0] já é o mais recente; mostramos os 5 mais recentes nessa ordem
        for row in st.session_state.history[:5]:
            sent_pt = normalize_sentiment(row["sentiment"])
            safe_txt = str(row["text"]).replace('"', "&quot;")
            st.markdown(
                f"""
                <div class="sample-row">
                    <span>"{safe_txt}"</span>
                    <div style="display:flex; align-items:center; gap:14px; white-space:nowrap;">
                        <span class="badge badge-{sent_pt}">{sent_pt}</span>
                        <strong>{float(row['score']):.2f}</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

elif page == "Histórico":
    with st.container(key="card_history"):
        st.markdown("### Histórico")
        st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)

elif page == "Configurações":
    with st.container(key="card_settings"):
        st.markdown("### Configurações")
        st.write("Motor atual: análise de polaridade com TextBlob.")
