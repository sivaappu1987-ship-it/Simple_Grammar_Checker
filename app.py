import streamlit as st
from grammar_checker import analyze_text

st.set_page_config(
    page_title="AI Grammar Checker",
    page_icon="✍️",
    layout="wide"
)

# -------------------------
# Custom Styling
# -------------------------

st.markdown("""
<style>

.main-header{
    text-align:center;
    padding:15px;
    border-radius:10px;
    background: linear-gradient(90deg,#4A00E0,#8E2DE2);
    color:white;
    font-size:40px;
    font-weight:bold;
}

.metric-box{
    background:#f1f3f6;
    padding:15px;
    border-radius:10px;
    text-align:center;
}

.corrected-box{
    background:#d4edda;
    padding:15px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------

st.markdown(
    '<div class="main-header">✍️ AI Grammar Checker</div>',
    unsafe_allow_html=True
)

st.write("")
st.write("### Enter your text")

user_text = st.text_area(
    "",
    height=250,
    placeholder="Type your paragraph here..."
)

# -------------------------
# Check Button
# -------------------------

if st.button("🚀 Check Grammar"):

    if user_text.strip() == "":
        st.warning("Please enter some text.")
    else:

        try:
            result = analyze_text(user_text)
        except Exception as error:
            st.error("Unable to analyze the text. Please try again.")
            st.exception(error)
            result = None

        if result is None:
            st.stop()

        st.write("")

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

        if result.get("message"):
            st.info(result["message"])

        st.divider()

        # -------------------------
        # Error Section
        # -------------------------

        st.subheader("❌ Detected Errors")

        if result["errors"]:

            for i, error in enumerate(result["errors"], start=1):

                st.error(
                    f"{i}. '{error['error']}' → {error['suggestion']}"
                )

                st.caption(error["message"])

        else:
            st.success("No grammar mistakes found!")

        st.divider()

        st.subheader("🧠 Sentence-by-Sentence Review")

        sentence_reports = result.get("sentence_reports", [])

        if sentence_reports:
            for idx, sentence in enumerate(sentence_reports, start=1):
                st.markdown(f"**Sentence {idx}:** {sentence['sentence']}")

                if sentence["errors"]:
                    for error in sentence["errors"]:
                        st.write(f"- **Error:** '{error['error']}'")
                        st.write(f"  - Suggestion: {error['suggestion']}")
                        st.caption(error["message"])
                else:
                    st.success("No grammatical errors found in this sentence.")

                st.info(f"Corrected sentence: {sentence['corrected']}")
                st.write("")
        else:
            st.info("No sentences were found or analyzed.")

        st.divider()

        # -------------------------
        # Corrected Text
        # -------------------------

        st.subheader("✅ Corrected Text")

        st.success(result["corrected_text"])

        st.download_button(
            label="📥 Download Corrected Text",
            data=result["corrected_text"],
            file_name="corrected_text.txt",
            mime="text/plain"
        )

        st.divider()

        st.subheader("📄 Original Text")

        st.info(user_text)