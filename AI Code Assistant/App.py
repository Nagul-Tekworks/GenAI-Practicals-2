

import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Code Assistant",
    page_icon="💻",
    layout="wide"
)

# --------------------------------------------------
# 2. Gemini API Configuration
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found! Check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-2.5-flash"

# --------------------------------------------------
# 3. Application Title
# --------------------------------------------------

st.title("💻 AI Code Assistant")

st.write(
    "Your AI programming assistant. "
    "Explain, debug, optimize and generate Python code."
)

# --------------------------------------------------
# 4. Code / Requirements Input
# --------------------------------------------------

task = st.selectbox(
    "What would you like the AI to do?",
    [
        "Explain Code",
        "Debug Code",
        "Optimize Code",
        "Generate Code",
        "Generate Test Cases"
    ]
)

if task == "Generate Code":
    input_label = "Enter your programming requirements:"
    input_placeholder = "Example: Create a Python program to calculate student grades."
else:
    input_label = "Enter your Python code:"
    input_placeholder = "Paste your Python code here..."

code_input = st.text_area(
    input_label,
    height=250,
    placeholder=input_placeholder
)

# --------------------------------------------------
# 5. Dynamic Prompt Generation
# --------------------------------------------------

if task == "Explain Code":

    prompt = f"""
    You are an experienced Python programming instructor.

    Explain the following Python code line by line.

    Include:
    1. Purpose of the code.
    2. Explanation of each line.
    3. Important Python concepts used.
    4. Example input and output.
    5. A simple summary.

    Code:
    {code_input}
    """

elif task == "Debug Code":

    prompt = f"""
    You are an experienced Python debugging assistant.

    Analyze the following Python code.

    Include:
    1. Identify syntax errors and logical errors.
    2. Explain why each error occurs.
    3. Provide corrected Python code.
    4. Explain the corrections.
    5. If no error is found, mention that and suggest improvements.

    Code:
    {code_input}
    """

elif task == "Optimize Code":

    prompt = f"""
    You are an expert Python developer.

    Optimize the following Python code.

    Include:
    1. Identify performance or readability issues.
    2. Provide optimized Python code.
    3. Explain the improvements.
    4. Compare the original and optimized approaches.
    5. Mention any trade-offs.

    Code:
    {code_input}
    """

elif task == "Generate Code":

    prompt = f"""
    You are an experienced Python developer.

    Generate Python code based on the following requirements.

    Include:
    1. Complete working Python code.
    2. Comments explaining important sections.
    3. Explanation of the implementation.
    4. Example input and output.
    5. Any assumptions made.

    Requirements:
    {code_input}
    """

elif task == "Generate Test Cases":

    prompt = f"""
    You are an experienced Python software tester.

    Generate test cases for the following Python code.

    Include:
    1. Normal test cases.
    2. Edge cases.
    3. Invalid input cases where applicable.
    4. Expected output for each test case.
    5. Python unittest code to execute the test cases.

    Code:
    {code_input}
    """

# --------------------------------------------------
# 6. Display Generated Prompt (For Learning)
# --------------------------------------------------

with st.expander("View Generated Prompt"):
    st.text(prompt)

# --------------------------------------------------
# 7. Generate AI Response
# --------------------------------------------------

if st.button("Generate Response", type="primary"):

    if not code_input.strip():

        st.warning("Please enter code or requirements first.")

    else:

        with st.spinner("Gemini is analyzing your request..."):

            try:

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=prompt
                )

                ai_response = response.text

                if ai_response:
                    st.subheader("AI Response")
                    st.markdown(ai_response)
                else:
                    st.warning("No response generated. Please try again.")

            except Exception as e:

                st.error(f"Error generating response: {e}")

# --------------------------------------------------
# 8. Footer
# --------------------------------------------------

st.divider()

st.caption("AI Code Assistant | Built using Python, Streamlit and Gemini API")
