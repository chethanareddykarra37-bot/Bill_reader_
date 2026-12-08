from datetime import date
import pandas as pd
import streamlit as st
from extractor import CATEGORIES

def bill_form(data, key):
    """Editable bill fields. Returns (bill, items)."""
    try:
        day = date.fromisoformat(data.get("date", ""))
    except ValueError:
        day = date.today()
        if data.get("date") is not None:
            st.warning("Date not read. Check the date below.")
    shop = st.text_input("Shop name", data.get("shop", ""), key=f"{key}s")
    a, b = st.columns(2)
    day = a.date_input("Date", day, format="DD/MM/YYYY", key=f"{key}d")
    cat = data.get("category")
    category = b.selectbox("Category", CATEGORIES,
                           CATEGORIES.index(cat) if cat in CATEGORIES else len(CATEGORIES) - 1, key=f"{key}c")
    frame = pd.DataFrame(data.get("items", []), columns=["name", "quantity", "price"]).astype(
        {"name": "object", "quantity": "float", "price": "float"})
    edited = st.data_editor(frame, num_rows="dynamic", hide_index=True, key=f"{key}i", column_config={
        "name": st.column_config.TextColumn("Item"),
        "quantity": st.column_config.NumberColumn("Qty", default=1.0),
        "price": st.column_config.NumberColumn("Line total (₹)", format="%.2f", default=0.0)})
    total = st.number_input("Total (₹)", value=float(data.get("total", 0)), format="%.2f", key=f"{key}t")
    items = [{"name": str(r["name"]).strip(),
              "quantity": 1.0 if pd.isna(r["quantity"]) else float(r["quantity"]),
              "price": 0.0 if pd.isna(r["price"]) else float(r["price"])}
             for r in edited.to_dict("records") if pd.notna(r["name"]) and str(r["name"]).strip()]
    added = sum(i["price"] for i in items)
    if items and abs(added - total) > 1:
        st.info(f"Items add up to ₹{added:,.2f}, total is ₹{total:,.2f}. Taxes or discounts can explain this.")
    return {"shop": shop.strip(), "date": day.isoformat(), "total": total, "category": category}, items
