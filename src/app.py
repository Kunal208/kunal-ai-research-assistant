import streamlit as st
import requests


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔎"
)


st.title("🔎 AI Research Assistant")

st.write(
    "Ask a question about the documents in the research database."
)


question = st.text_input(
    "Ask a question:"
)


if st.button("Ask"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={"question": question}
            )

            data = response.json()

            if response.status_code == 200:

                st.subheader("Answer")

                st.write(data["answer"])

                st.caption(
                    f"Source: {data.get('source', 'Unknown')}"
                )

            else:
                st.error(
                    f"Error: {data.get('detail', 'Unknown error')}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to the FastAPI server. "
                "Make sure uvicorn is running."
            )