
import streamlit as st
def load_css():
    with open("assets/style.css", "r") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

from ai_engine import (
    explain_code,
    detect_bugs,
    optimize_code,
    generate_code
)

st.set_page_config(
    page_title="AI Code Mentor",
    page_icon="💻",
    layout="wide"
)

# Custom dark theme
st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #e5e7eb;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #f8fafc;
}
div.stButton > button {
    background: #6366f1;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 0.6rem 1rem;
    font-weight: 600;
}
div.stButton > button:hover {
    background: #4f46e5;
    color: white;
}
textarea {
    background: #111827 !important;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("💻 AI Code Mentor")
st.sidebar.caption("Your intelligent programming assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Code Explanation",
        "Bug Detection",
        "Code Optimization",
        "Code Generation"
    ]
)

languages = ["Python", "Java", "C++"]

def language_selector():
    return st.selectbox("Programming Language", languages)

st.title("💻 AI Code Mentor")
st.caption("Understand • Debug • Optimize • Generate")

if page == "Dashboard":
    st.subheader("Welcome to your AI Programming Workspace")

    st.write(
        "An intelligent coding assistant powered by Generative AI."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Supported Languages", "3")

    with col2:
        st.metric("AI Tools", "4")

    with col3:
        st.metric("Powered By", "Gemini")

    st.divider()

    st.subheader("Available AI Tools")

    st.write("🧠 Code Explanation — Understand code line by line.")
    st.write("🐛 Bug Detection — Identify potential programming errors.")
    st.write("⚡ Code Optimization — Improve code quality.")
    st.write("✨ Code Generation — Generate code from instructions.")

elif page in [
    "Code Explanation",
    "Bug Detection",
    "Code Optimization"
]:
    st.subheader(page)

    language = language_selector()

    code = st.text_area(
        "Enter your code",
        height=300,
        placeholder="Paste your code here..."
    )

    if st.button("Run AI Analysis", use_container_width=True):
        if not code.strip():
            st.warning("Please enter some code first.")
        else:
            with st.spinner("AI is analyzing your code..."):
                if page == "Code Explanation":
                    result = explain_code(code, language)

                elif page == "Bug Detection":
                    result = detect_bugs(code, language)

                else:
                    result = optimize_code(code, language)

            st.subheader("AI Analysis Result")
            st.markdown(result)

elif page == "Code Generation":
    st.subheader("✨ AI Code Generator")

    language = language_selector()

    requirement = st.text_area(
        "Describe what you want to build",
        height=180,
        placeholder="Example: Create a program to check whether a number is prime."
    )

    if st.button("Generate Code", use_container_width=True):
        if not requirement.strip():
            st.warning("Please enter your requirement.")
        else:
            with st.spinner("Generating your code..."):
                result = generate_code(requirement, language)

            st.subheader("Generated Code")
            st.code(result, language=language.lower() if language != "C++" else "cpp")
