# 💬 Groq Chat

A simple Streamlit chat app for [Groq](https://groq.com) models. If one model fails or returns nothing, the next one is tried.

## Deploy on Streamlit

1. Go to https://share.streamlit.io and create an app from this repository.
2. Set the main file to `app.py`.
3. Under **Advanced settings → Secrets**, add `GROQ_API_KEY = "your-key-here"`
4. Click **Deploy**.

Get a key at https://console.groq.com/keys. Never put it in the code. Anyone who can open the app uses your Groq quota.

## Run locally

```bash
pip install -r requirements.txt
export GROQ_API_KEY="your-key-here"      # PowerShell: $env:GROQ_API_KEY="your-key-here"
streamlit run app.py
```

## Releases

See the **Releases** page of this repository for versions and downloads.
