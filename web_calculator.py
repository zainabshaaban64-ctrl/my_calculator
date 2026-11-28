import streamlit as st
st.title("my calculator")
st.write("welcome! let's do some calculations.")
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)
operation = st.selectbox("Choose an operation", ["Addition(+)", "Subtraction(-)", "Multiplication(*)", "Division(/)", "Floor Division(//)", "Modulus(%)", "Exponentiation(**)"])
if st.button("Calculator"):
    result = None    
    if operation =="Addition(+)":
        result =num1 + num2
    elif operation =="Subtraction(-)":
        result =num1 - num2
    elif operation =="Multiplication(*)":
        result =num1 * num2
    elif operation =="Division(/)":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("cannot divide by zero")
            result = None
    elif operation =="Floor Division(//)":
        result = num1 // num2
    elif operation =="Modulus(%)":
        result = num1 % num2
    elif operation =="Exponentiation(**)":
        result = num1 ** num2
    if result is not None :
        st.success (f"The answer is:{result}")
                    