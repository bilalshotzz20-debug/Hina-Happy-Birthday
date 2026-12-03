from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Little World for Hina ♡",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Keep the Streamlit shell minimal so the birthday experience takes center stage.
st.markdown(
    """
    <style>
      [data-testid="stHeader"], [data-testid="stToolbar"],
      [data-testid="stDecoration"], footer, #MainMenu {
        display: none !important;
      }
      .block-container {
        padding: 0 !important;
        max-width: 100% !important;
      }
      html, body, [data-testid="stAppViewContainer"], .stApp {
        background: #fffaf6 !important;
      }
      iframe {
        border: 0 !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "hina_birthday_animated.html"
html = html_path.read_text(encoding="utf-8")

# The animation, canvas drawing, falling petals and Web Audio melody run inside
# this component. The visitor starts the music with the on-screen surprise button.
components.html(html, height=900, scrolling=False)
