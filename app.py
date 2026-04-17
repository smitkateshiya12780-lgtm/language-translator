import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translator", page_icon="🌐")

st.title("🌐 Language Translation Tool")
st.markdown("Translate text instantly between multiple languages")

# Language list
languages = {
    "English": "en",
    "Hindi": "hi",
    "Gujarati": "gu",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese (Simplified)": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Japanese": "ja"
}

lang_names = list(languages.keys())

# UI Layout
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("Select Source Language", lang_names)

with col2:
    target_lang = st.selectbox("Select Target Language", lang_names)

# Text input
text_input = st.text_area("Enter Text", height=150)

# Translate button
if st.button("Translate 🚀"):
    if text_input.strip() == "":
        st.warning("Please enter some text")
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text_input)

            st.success("Translation Successful ✅")
            st.subheader("Translated Text:")

            # Show translated text
            st.text_area("Result", translated, height=150)

            # Real Copy Button (JavaScript)
            copy_code = f"""
            <script>
            function copyText() {{
                var text = `{translated}`;
                navigator.clipboard.writeText(text);
                alert("Copied to clipboard!");
            }}
            </script>

            <button onclick="copyText()" style="
                background-color:#4CAF50;
                color:white;
                padding:10px 20px;
                border:none;
                border-radius:8px;
                cursor:pointer;">
                Copy to Clipboard 📋
            </button>
            """

            st.components.v1.html(copy_code, height=70)

        except Exception as e:
            st.error(f"Error: {e}")