import streamlit as st

from model.predict import inference, load_model

st.set_page_config(page_title="Spam Detector", page_icon="📧")
st.title("📧 Spam Message Detector")
st.write("Paste an English message to check whether it is spam.")


@st.cache_resource
def get_model():
    return load_model()


try:
    model = get_model()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()

text = st.text_area("Message", height=180)

if st.button("Check", type="primary"):
    if not text.strip():
        st.warning("Please enter a message first.")
    else:
        result = inference(text, model)
        p = result["spam_probability"]
        if result["label"] == "spam":
            st.error(f"Spam (confidence {p:.1%})")
        else:
            st.success(f"Not spam (confidence {1 - p:.1%})")
        st.progress(p, text=f"Spam probability: {p:.1%}")
