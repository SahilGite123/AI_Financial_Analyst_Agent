
import streamlit as st

from agent import create_agent_executor

st.set_page_config(page_title="AI Financial Analyst Assistant", layout="wide")
st.title("🤖 AI Financial Analyst Assistant")


@st.cache_resource
def get_agent_executor():
    return create_agent_executor()

agent_executor = get_agent_executor()

user_query = st.text_input(
    "Ask a question about a public company...", 
    placeholder="e.g., What is the stock price of Apple and what are its biggest risks?"
)

if st.button("Get Answer"):
    if user_query:
        with st.spinner("Thinking..."):
            # Execute the agent
            response = agent_executor.invoke({"input": user_query})
            st.markdown(response['output'])
    else:
        st.warning("Please enter a question.")