# streamlit_app/home.py

import sys
from pathlib import Path

import streamlit as st

# -------------------------------------------------------------------
# Make sure the local "backend" package is importable
# -------------------------------------------------------------------
# This file is in:  PHASE_2/streamlit_app/home.py
# Backend lives in: PHASE_2/streamlit_app/backend/
# So we add the streamlit_app folder to sys.path
BASE_DIR = Path(__file__).resolve().parent          # .../PHASE_2/streamlit_app
sys.path.insert(0, str(BASE_DIR))

from backend.database import init_db
from backend.shg_ops import get_shgs
from backend.tx_ops import get_transactions
from backend.product_ops import get_products
from backend.business_logic import compute_summary_and_advice
from components.ui_cards import section_header, glass_card
from components.charts import income_expense_chart

# -------------------------------------------------------------------
# Streamlit page config
# -------------------------------------------------------------------
st.set_page_config(
    page_title="SHG OS — Home",
    page_icon="🤝",
    layout="wide"
)

# -------------------------------------------------------------------
# Initialise DB (creates tables if not present)
# -------------------------------------------------------------------
init_db()

# -------------------------------------------------------------------
# Main UI
# -------------------------------------------------------------------
section_header(
    "SHG Business & Credibility OS",
    "🤝",
    "Glassmorphism dashboard for Self-Help Groups"
)

shgs = get_shgs()

if not shgs:
    st.info("Start by creating your first SHG in the *SHG Management* page from the sidebar.")
else:
    # Build label -> id mapping
    labels = [
        f"{name} ({village})" if village else name
        for (id_, name, village, d, s) in shgs
    ]
    id_map = {labels[i]: shgs[i][0] for i in range(len(shgs))}

    selected = st.selectbox("Select SHG to view health snapshot", labels)
    shg_id = id_map[selected]

    txs = get_transactions(shg_id)
    products = get_products(shg_id)

    total_income, total_expense, balance, score, inventory_value, rec = compute_summary_and_advice(
        txs,
        products
    )

    c1, c2, c3, c4 = st.columns(4)
    glass_card("Total Income", f"₹{total_income:,.0f}", "All-time inflows", "💰", "accent")
    glass_card("Total Expense", f"₹{total_expense:,.0f}", "All-time outflows", "📤", "accent")
    glass_card(
        "Net Balance",
        f"₹{balance:,.0f}",
        "Approx cash position",
        "📊",
        "success" if balance >= 0 else "danger"
    )
    glass_card("Credibility Score", f"{score}/100", "Discipline & consistency", "⭐", "accent")

    st.markdown(" ")
    section_header("Cashflow Trend", "📈", "Income vs expense over time")
    income_expense_chart(txs)

    section_header("Coach Insight", "🧠")
    st.write(rec)