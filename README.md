# Bill and Receipt Reader

## Run (Python 3.10+)
    pip install -r requirements.txt
    streamlit run app.py

Get a free key at https://aistudio.google.com. Copy `.streamlit/secrets.toml.example`
to `.streamlit/secrets.toml` and paste the key, or type it into the app.
If the model is unavailable to your key, set the `GEMINI_MODEL` environment variable.

## Features
1. Camera or file upload
2. Gemini reads shop, date, items, total (plus category) as JSON
3. Editable review before saving
4. SQLite storage (`bills.db`), CSV export
5. Monthly charts by shop and category
6. Search by shop, item, category, date and amount; edit or delete
7. Duplicate warning: same file, similar photo, or same shop, date and total
