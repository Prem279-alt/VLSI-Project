import streamlit as st

st.title("VLSI Digital Circuit Simulator")
st.subheader("Design and Simulation Using Verilog HDL")

st.write("Developed by: Prem Giri")
st.write("Roll Number: 2025042004")

st.header("Logic Gates")

A = st.selectbox("Input A", [0, 1])
B = st.selectbox("Input B", [0, 1])

st.write("AND:", A & B)
st.write("OR:", A | B)
st.write("NAND:", 1 - (A & B))
st.write("NOR:", 1 - (A | B))
st.write("XOR:", A ^ B)
st.write("NOT A:", 1 - A)
