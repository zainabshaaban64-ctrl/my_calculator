import streamlit as st
import re

st.set_page_config(
    page_title="Zainab's Calculator",
    page_icon="",
    layout="centered"
)

st.title(" Zainab's Calculator")
st.write("Welcome! Let's calculate something.")

st.markdown("---")

if "calculation" not in st.session_state:
    st.session_state.calculation = ""

def clear_calculation():
    st.session_state.calculation = ""

expression = st.text_input(
    "Enter your calculation:",
    placeholder="Example: 10 + 5 + 2",
    key="calculation"
)

col1, col2 = st.columns(2)

with col1:
    calculate = st.button("Calculate", use_container_width=True)

with col2:
    st.button(
        "Clear",
        on_click=clear_calculation,
        use_container_width=True
    )

if calculate:
    if not expression.strip():
        st.warning("Please enter a calculation first.")

    elif not re.fullmatch(r"[0-9+\-*/().% \t]+", expression):
        st.error("Please use numbers and valid arithmetic operators only.")

    else:
        try:
            result = eval(
                expression,
                {"_builtins_": {}},
                {}
            )
            st.success(f"Answer: {result}")

        except ZeroDivisionError:
            st.error("Cannot divide by zero.")

        except (SyntaxError, TypeError, ValueError):
            st.error("Invalid calculation. Please check your expression.")

st.markdown("---")
st.caption("Made with Python by Zainab ")
st.caption("Supports +, -, ×, ÷, brackets and decimals.")
