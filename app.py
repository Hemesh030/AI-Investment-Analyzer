import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="AI Investment Analyzer")

st.title("AI Investment Recommendation System")

uploaded_file = st.file_uploader(
    "Upload Annual Report PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF Uploaded Successfully")

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    if st.button("Analyze Company"):

        st.subheader("Investment Analysis")

        text_lower = text.lower()

        risk = 50
        recommendation = "HOLD"

        
        if "profit" in text_lower:
            risk -= 15

        if "growth" in text_lower:
            risk -= 15

        if "revenue" in text_lower:
            risk -= 10

        if "debt" in text_lower:
            risk += 20

        if "loss" in text_lower:
            risk += 20

        # Limits
        if risk < 5:
            risk = 5

        if risk > 95:
            risk = 95

        # Recommendation
        if risk < 30:
            recommendation = "BUY"
        elif risk > 60:
            recommendation = "AVOID"
        else:
            recommendation = "HOLD"

        confidence = 100 - risk

        st.metric("Recommendation", recommendation)
        st.metric("Risk Percentage", f"{risk}%")
        st.metric("Confidence Percentage", f"{confidence}%")

        st.write("### Analysis Summary")

        if recommendation == "BUY":
            st.success(
                "The company shows positive indicators such as profit, revenue, and growth."
            )

        elif recommendation == "HOLD":
            st.warning(
                "The company shows mixed signals. Further analysis is recommended."
            )

        else:
            st.error(
                "The company shows risk indicators such as debt or losses."
            )

        st.write("### Extracted Report Preview")
        st.write(text[:1000])