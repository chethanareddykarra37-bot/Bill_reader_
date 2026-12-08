from datetime import date
import streamlit as st
import database as db

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=DM+Sans:wght@400;500;700&display=swap');
.stApp, .stApp p, .stApp label, .stApp input, .stApp button {font-family:'DM Sans',sans-serif}
.stApp h1, .stApp h2, .stApp h3 {font-family:'Bricolage Grotesque',sans-serif}
.block-container {max-width:1180px; padding-top:3.5rem}
header[data-testid="stHeader"] {background:transparent}
.stAppDeployButton, #MainMenu, footer {display:none}
.hero {background:linear-gradient(120deg,#123C35,#1D6B57); color:#fff; border-radius:24px;
  padding:32px 36px; display:flex; flex-wrap:wrap; gap:20px; justify-content:space-between; align-items:center; margin-bottom:12px}
.hero h1 {color:#fff; font-size:2.4rem; padding:0; margin:0}
.hero p {color:#D5E8E1; margin:6px 0 0}
.stat {background:#F4B942; color:#123C35; border-radius:16px; padding:14px 22px}
.stat b {display:block; font:800 1.8rem 'Bricolage Grotesque',sans-serif}
.st-key-capture, .st-key-review, .st-key-filters, .st-key-detail, [data-testid="stMetric"], [data-testid="stPlotlyChart"]
  {background:#fff; border-radius:18px; box-shadow:0 8px 28px rgba(18,60,53,.08)}
[data-testid="stPlotlyChart"] {padding:8px}
.stButton button, .stDownloadButton button {border-radius:999px; font-weight:700; min-height:2.8rem}
.st-key-capture .stButton button {width:100%}
.receipt {background:#fff; max-width:380px; margin:0 auto; padding:30px 30px 38px; color:#123C35;
  filter:drop-shadow(0 8px 14px rgba(18,60,53,.12));
  -webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/18px 100%;
  mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/18px 100%}
.receipt h3 {text-align:center; border-bottom:2px dashed #B9CCC5; padding-bottom:14px}
.receipt div {display:flex; gap:14px; padding:12px 0; border-bottom:1px dashed #D5E2DD}
.receipt b {color:#1D6B57}
</style>"""

def apply():
    st.html(CSS)

def hero(title, subtitle):
    df = db.bills()
    spent = df[df.date.str.startswith(date.today().strftime("%Y-%m"))].total.sum()
    st.html(f'<div class="hero"><div><h1>{title}</h1><p>{subtitle}</p></div>'
            f'<div class="stat">Spent this month<b>₹{spent:,.0f}</b></div></div>')

def empty_receipt():
    steps = ["Upload or photograph your bill", "Select Read bill", "Check the details and save"]
    rows = "".join(f"<div><b>{i}</b>{s}</div>" for i, s in enumerate(steps, 1))
    st.html(f'<div class="receipt"><h3>How it works</h3>{rows}</div>')
