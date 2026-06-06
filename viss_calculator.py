import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="Viss → Kg & MMK Calculator",
    page_icon="⚖️",
    layout="centered"
)

# --- Custom Styling ---
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;700&family=IBM+Plex+Sans:wght@300;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'IBM Plex Sans', sans-serif;
            background-color: #0f0f0f;
            color: #f0ede6;
        }

        .main {
            background-color: #0f0f0f;
        }

        h1 {
            font-family: 'IBM Plex Mono', monospace;
            font-size: 2rem;
            color: #f5c842;
            letter-spacing: -1px;
        }

        .result-box {
            background: #1a1a1a;
            border: 1px solid #f5c842;
            border-radius: 8px;
            padding: 20px 28px;
            margin-top: 16px;
            font-family: 'IBM Plex Mono', monospace;
        }

        .result-label {
            font-size: 0.75rem;
            color: #888;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 4px;
        }

        .result-value {
            font-size: 2rem;
            font-weight: 700;
            color: #f5c842;
        }

        .result-unit {
            font-size: 0.85rem;
            color: #aaa;
            margin-top: 2px;
        }

        .divider {
            border: none;
            border-top: 1px solid #2a2a2a;
            margin: 24px 0;
        }

        footer {
            color: #444;
            font-size: 0.75rem;
            text-align: center;
            margin-top: 40px;
        }
    </style>
""", unsafe_allow_html=True)

# --- Conversion Constants ---
VISS_TO_KG = 1.6329  # 1 viss = 1.6329 kg
MMK_PER_KG = 25000   # 1 kg = 25,000 MMK

# --- Header ---
st.markdown("# ⚖️ Viss Calculator")
st.markdown("Convert **Viss → Kilograms → MMK** instantly.")
st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# --- Input ---
viss_input = st.number_input(
    "Enter amount in **Viss**",
    min_value=0.0,
    value=0.0,
    step=0.5,
    format="%.4f"
)

# --- Calculation ---
kg = viss_input * VISS_TO_KG
mmk = kg * MMK_PER_KG

# --- Results ---
if viss_input > 0:
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("### Results")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="result-box">
            <div class="result-label">Weight in Kilograms</div>
            <div class="result-value">{kg:,.4f}</div>
            <div class="result-unit">kg</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="result-box">
            <div class="result-label">Value in MMK</div>
            <div class="result-value">{mmk:,.0f}</div>
            <div class="result-unit">Myanmar Kyat (MMK)</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.info(f"📌 **Formula:** {viss_input} viss × 1.6329 = **{kg:,.4f} kg** × 25,000 = **{mmk:,.0f} MMK**")

else:
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("_Enter a value above to see the conversion._")

# --- Footer ---
st.markdown("""
<footer>
    1 Viss = 1.6329 kg &nbsp;|&nbsp; 1 kg = 25,000 MMK
</footer>
""", unsafe_allow_html=True)
