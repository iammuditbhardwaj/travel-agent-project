import streamlit as st

st.set_page_config(
    page_title="Travel Planning AI Agent",
    layout="wide"
)

st.title("✈ Travel Planning AI Agent")

st.write("Ask questions about flights, hotels, weather, and travel budgets.")

try:
    from agent import agent

    st.success("Agent Loaded Successfully")

except Exception as e:
    st.error(f"Agent Import Error: {str(e)}")
    st.stop()

question = st.text_input(
    "Ask anything about travel"
)

if st.button("Ask"):

    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Thinking..."):

                response = agent.run(question)

            st.subheader("Response")
            st.write(response)

        except Exception as e:
            st.error(f"Agent Error: {str(e)}")