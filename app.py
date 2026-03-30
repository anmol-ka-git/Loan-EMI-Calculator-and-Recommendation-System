import streamlit as st

st.set_page_config(page_title="Loan EMI Calculator", layout="centered")

st.title("💰 Loan EMI Calculator & Recommendation System")

# -----------------------------
# 🏦 BANK POLICY (FIXED RATE)
# -----------------------------
FIXED_RATE = 9.5  # Example: Bank interest rate

st.info(f"🏦 Interest Rate (Fixed by Bank): {FIXED_RATE}%")

# -----------------------------
# 📊 EMI CALCULATOR
# -----------------------------
st.header("📊 Calculate Your EMI")

P = st.number_input("Loan Amount (₹)", value=500000)
years = st.number_input("Tenure (Years)", value=5)

# Convert values
r = FIXED_RATE / (12 * 100)
n = int(years * 12)

# EMI calculation
EMI = (P * r * (1 + r)**n) / ((1 + r)**n - 1)
total_payment = EMI * n
total_interest = total_payment - P

# -----------------------------
# 📌 RESULTS
# -----------------------------
st.subheader("📌 Loan Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Monthly EMI", f"₹{round(EMI,2)}")
col2.metric("Total Payment", f"₹{round(total_payment,2)}")
col3.metric("Total Interest", f"₹{round(total_interest,2)}")

# -----------------------------
# 💡 INSIGHT
# -----------------------------
st.subheader("💡 Insight")

if years > 10:
    st.warning("⚠️ Longer tenure reduces EMI but increases total interest")
else:
    st.success("✅ Shorter tenure saves total interest")

# -----------------------------
# ⚖️ LOAN COMPARISON (TENURE BASED)
# -----------------------------
st.header("⚖️ Compare Different Tenures")

years2 = st.number_input("Compare with another tenure (Years)", value=10)

n2 = int(years2 * 12)

EMI2 = (P * r * (1 + r)**n2) / ((1 + r)**n2 - 1)
interest2 = EMI2 * n2 - P

st.subheader("📊 Comparison Result")

st.write(f"Tenure 1 ({years} yrs) → EMI: ₹{round(EMI,2)} | Interest: ₹{round(total_interest,2)}")
st.write(f"Tenure 2 ({years2} yrs) → EMI: ₹{round(EMI2,2)} | Interest: ₹{round(interest2,2)}")

# Recommendation
if total_interest < interest2:
    st.success("✅ Shorter tenure is better (less total interest)")
elif interest2 < total_interest:
    st.success("⚠️ Longer tenure has lower EMI but higher interest")
else:
    st.info("⚖️ Both options are equal")

# -----------------------------
# 📊 VISUAL COMPARISON
# -----------------------------
#st.subheader("📊 Interest Comparison Chart")

#st.bar_chart({
 #   "Tenure 1": [total_interest],
  #  "Tenure 2": [interest2]
#})
