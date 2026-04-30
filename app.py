import streamlit as st
from model import predict_news
from utils import fact_check, analyze_text_quality

st.set_page_config(page_title="AI Fact Checker", layout="centered")

st.title("Advanced AI News Fact Checker")

user_input = st.text_area("Paste news article:")

if st.button("Analyze"):
    
    if not user_input.strip():
        st.warning("Enter some text")
    
    else:
        pred, score = predict_news(user_input)
        api_result = fact_check(user_input)
        quality = analyze_text_quality(user_input)

        st.subheader("Analysis")

        st.write("Text Quality:", quality)

        if pred == 1:
            st.success(f" Likely Real ({round(score*100,2)}%)")
        else:
            st.error(f" Likely Fake ({round(score*100,2)}%)")

        st.write("Fact Check:", api_result)

        # ChatGPT-like explanation
        st.subheader(" Explanation")
        
        if pred == 1:
            st.write("This content appears consistent with real-world reporting patterns.")
        else:
            st.write("This content shows patterns often associated with misinformation.")