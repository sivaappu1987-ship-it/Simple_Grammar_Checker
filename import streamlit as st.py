import streamlit as st
from grammar_checker import analyze_text

st.set_page_config(
    page_title="AI Grammar Checker",
    page_icon="✍",
    layout="wide"
)

# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>",
                unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">✍ AI Grammar Checker</div>',
    unsafe_allow_html=True
)

st.write("")
st.write("### Enter Text")

user_text = st.text_area(
    "",
    height=250,
    placeholder="Type your text here..."
)

if st.button("🚀 Check Grammar"):

    if user_text.strip():

        result = analyze_text(user_text)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Grammar Score",
            f"{result['score']}%"
        )

        col2.metric(
            "Words",
            result['word_count']
        )

        col3.metric(
            "Sentences",
            result['sentence_count']
        )

        col4.metric(
            "Errors",
            result['error_count']
        )

        st.divider()

        st.subheader("Detected Errors")

        if result["errors"]:

            for i, err in enumerate(result["errors"], start=1):

                st.error(
                    f"{i}. {err['error']} → {', '.join(err['suggestion'])}"
                )

                st.caption(err["message"])

        else:
            st.success("No grammar mistakes found!")

        st.divider()

        st.subheader("Corrected Text")

        st.success(result["corrected_text"])

        st.download_button(
            "📥 Download Corrected Text",
            result["corrected_text"],
            file_name="corrected_text.txt"
        )

    else:
        st.warning("Please enter some text.")