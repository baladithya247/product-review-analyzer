import streamlit as st
import json
from model import analyze_review

st.set_page_config(page_title="Product Review Analyzer", page_icon="🔍")
st.title("🔍 Product Review Analyzer")
st.caption("Powered by Gemini AI")

# Sidebar with test cases
st.sidebar.header("Try a test case")
test_cases = {
    "Positive review": "This laptop is blazing fast and the display is absolutely stunning. Build quality is top notch and the battery lasts all day!",
    "Negative review": "Terrible product. It broke after two days of use. Customer support completely ignored my complaints. Waste of money.",
    "Mixed sentiment": "Great camera quality and the design looks premium, but the software crashes constantly and the charging speed is very slow."
}

selected = st.sidebar.radio("Select a sample:", list(test_cases.keys()))
if st.sidebar.button("Load sample"):
    st.session_state["review_input"] = test_cases[selected]

# Main input
review = st.text_area(
    "Paste your product review here:",
    value=st.session_state.get("review_input", ""),
    height=120,
    placeholder="e.g. Great camera but battery drains quickly..."
)

if st.button("Analyze Review", type="primary"):
    if not review.strip():
        st.warning("Please enter a review first.")
    else:
        with st.spinner("Analyzing..."):
            try:
                result = analyze_review(review)

                # Metrics row
                col1, col2, col3 = st.columns(3)
                col1.metric("Sentiment", result.sentiment)
                col2.metric("Score", f"{result.sentiment_score:.1f} / 1.0")
                col3.metric("Key Points", len(result.key_points))

                # Key points
                st.subheader("Key Points")
                for point in result.key_points:
                    st.markdown(f"- {point}")

                # Summary
                st.subheader("Summary")
                st.info(result.summary)

                # Raw JSON expander
                with st.expander("View raw JSON output"):
                    st.json(result.model_dump())

            except Exception as e:
                st.error(f"Something went wrong: {e}")