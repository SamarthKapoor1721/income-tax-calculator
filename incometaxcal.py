import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Income Tax Analytics App", layout="centered")

st.title("📊 Income Tax Analytics Calculator")
st.write("Smart financial tax estimation dashboard")

# ---------------- USER INPUT ----------------
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=18, max_value=100, step=1)
income = st.number_input("Enter your Annual Income (₹)", min_value=0)

regime = st.radio("Select Tax Regime", ["Old Regime", "New Regime"])

# ---------------- DEDUCTIONS ----------------
st.subheader("Deductions (Old Regime Only)")
sec80c = st.number_input("80C Investments (₹)", 0)
sec80d = st.number_input("Medical Insurance 80D (₹)", 0)
deductions = sec80c + sec80d

# ---------------- TAX SLABS ----------------
old_regime = pd.DataFrame({
    "Limit": [250000, 500000, 1000000, np.inf],
    "Rate": [0.0, 0.05, 0.20, 0.30]
})

new_regime = pd.DataFrame({
    "Limit": [300000, 600000, 900000, 1200000, 1500000, np.inf],
    "Rate": [0.0, 0.05, 0.10, 0.15, 0.20, 0.30]
})

df = old_regime if regime == "Old Regime" else new_regime

# ---------------- TAX FUNCTION ----------------
def calculate_tax(income, df):
    tax = 0
    prev_limit = 0

    for limit, rate in zip(df["Limit"], df["Rate"]):
        taxable_amount = min(income, limit - prev_limit)
        if taxable_amount > 0:
            tax += taxable_amount * rate
            income -= taxable_amount
        prev_limit = limit
    return tax

# ---------------- CALCULATION ----------------
if st.button("Calculate Tax"):

    if income <= 0:
        st.error("Income must be greater than zero")
    else:
        taxable_income = income - deductions if regime == "Old Regime" else income
        tax_amount = calculate_tax(taxable_income, df)
        net_income = income - tax_amount

        st.success(f"Tax calculated successfully for {name}")

        result_df = pd.DataFrame({
            "Name": [name],
            "Regime": [regime],
            "Income": [income],
            "Deductions": [deductions],
            "Taxable Income": [taxable_income],
            "Tax Payable": [tax_amount],
            "Net Income": [net_income]
        })

        st.dataframe(result_df)

        # ---------------- VISUALIZATION ----------------
        st.subheader("Tax Breakdown Visualization")
        labels = ['Tax Paid', 'Remaining Income']
        values = [tax_amount, net_income]

        fig, ax = plt.subplots()
        ax.pie(values, labels=labels, autopct='%1.1f%%')
        st.pyplot(fig)
