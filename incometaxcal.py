import streamlit as st
import numpy as np
import pandas as pd

st.title("💰 Income Tax Calculator")

st.write("Enter your annual income details")

# User Inputs
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=18, max_value=100, step=1)
income = st.number_input("Enter your Annual Income (₹)", min_value=0)

# Tax Slabs Data using Pandas
tax_data = {
    "Slab": ["0-2.5L", "2.5L-5L", "5L-10L", "10L+"],
    "Rate": [0.0, 0.05, 0.20, 0.30],
    "Limit": [250000, 500000, 1000000, np.inf]
}

df = pd.DataFrame(tax_data)

# Tax Calculation Function
def calculate_tax(income):
    tax = 0
    remaining_income = income

    slabs = np.array(df["Limit"])
    rates = np.array(df["Rate"])

    prev_limit = 0

    for limit, rate in zip(slabs, rates):
        taxable_amount = min(remaining_income, limit - prev_limit)
        if taxable_amount > 0:
            tax += taxable_amount * rate
            remaining_income -= taxable_amount
        prev_limit = limit

    return tax

# Button
if st.button("Calculate Tax"):
    tax_amount = calculate_tax(income)
    net_income = income - tax_amount

    result_df = pd.DataFrame({
        "Name": [name],
        "Age": [age],
        "Income": [income],
        "Tax Payable": [tax_amount],
        "Net Income After Tax": [net_income]
    })

    st.success(f"Tax Calculated Successfully for {name}!")
    st.dataframe(result_df)