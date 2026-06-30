import streamlit as st

from app.main import run_finance_agent

st.set_page_config(page_title="Finance AI Agent", layout="wide")

st.title("📊 Finance AI Agent")
st.subheader("Ask about any company (stocks, market, analysis)")


question = st.text_input("Enter your question:", placeholder="e.g. Should I invest in Apple (AAPL)?")

if st.button("Analyze"):
    if question.strip():

        with st.spinner("Analyzing company data + market signals..."):
            result = run_finance_agent(question)

        st.success("Analysis Complete")

        st.markdown("## 🧠 Final Investment Insight")
        st.write(result["answer"])

     
        with st.expander("📄 Company Report"):
            st.write(result["company_report"])

        with st.expander("📈 Market Report"):
            st.write(result["market_report"])

        with st.expander("🛠 Tools Used"):
            st.write(result["tools_called"])

    else:
        st.warning("Please enter a valid question.")