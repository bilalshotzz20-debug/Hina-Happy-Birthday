# Hina Birthday Surprise — Streamlit

A Streamlit wrapper for the animated birthday experience.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Upload `app.py`, `hina_birthday_animated.html`, and `requirements.txt` to a GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Choose **Create app**, select the repository and branch, and set the main file to `app.py`.
4. Deploy. Streamlit will install the dependency from `requirements.txt`.

The melody starts only after the visitor taps **OPEN YOUR SURPRISE**, because browsers require a user gesture before audio can play.
