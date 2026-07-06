import streamlit as st

# ----------------------------
# Custom Exception
# ----------------------------
class InsufficientBalanceError(Exception):
    pass

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Bank Account System",
    page_icon="🏦",
    layout="wide"
)

# ----------------------------
# Session State
# ----------------------------
if "balance" not in st.session_state:
    st.session_state.balance = 1000.0

if "total_deposit" not in st.session_state:
    st.session_state.total_deposit = 0.0

if "total_withdraw" not in st.session_state:
    st.session_state.total_withdraw = 0.0

if "transactions" not in st.session_state:
    st.session_state.transactions = 0

# ----------------------------
# Header
# ----------------------------
st.title("🏦 Smart Bank Management System")
st.subheader("👋 Welcome to Smart Bank")

st.markdown("---")

# ----------------------------
# Dashboard Cards
# ----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="💳 Current Balance",
        value=f"₹{st.session_state.balance:.2f}"
    )

with col2:
    st.metric(
        label="💰 Total Deposits",
        value=f"₹{st.session_state.total_deposit:.2f}"
    )

with col3:
    st.metric(
        label="💸 Total Withdrawals",
        value=f"₹{st.session_state.total_withdraw:.2f}"
    )

with col4:
    st.metric(
        label="📊 Transactions",
        value=st.session_state.transactions
    )

st.markdown("---")

# ----------------------------
# Menu
# ----------------------------
option = st.selectbox(
    "Choose Operation",
    (
        "Deposit Money",
        "Withdraw Money",
        "Check Balance"
    )
)

# ----------------------------
# Deposit
# ----------------------------
if option == "Deposit Money":

    amount = st.number_input(
        "Enter Deposit Amount",
        min_value=0.0,
        step=100.0
    )

    if st.button("Deposit"):

        try:

            if amount <= 0:
                raise ValueError(
                    "Amount must be greater than zero."
                )

            st.session_state.balance += amount
            st.session_state.total_deposit += amount
            st.session_state.transactions += 1

            st.success("✅ Deposit Successful!")

        except ValueError as e:
            st.error(e)

# ----------------------------
# Withdraw
# ----------------------------
elif option == "Withdraw Money":

    amount = st.number_input(
        "Enter Withdrawal Amount",
        min_value=0.0,
        step=100.0
    )

    if st.button("Withdraw"):

        try:

            if amount <= 0:
                raise ValueError(
                    "Amount must be greater than zero."
                )

            if amount > st.session_state.balance:
                raise InsufficientBalanceError(
                    "Insufficient Balance!"
                )

            st.session_state.balance -= amount
            st.session_state.total_withdraw += amount
            st.session_state.transactions += 1

            st.success("✅ Withdrawal Successful!")

        except ValueError as e:
            st.error(e)

        except InsufficientBalanceError as e:
            st.error(e)

# ----------------------------
# Balance
# ----------------------------
elif option == "Check Balance":

    st.success(
        f"Current Balance : ₹{st.session_state.balance:.2f}"
    )

st.markdown("---")
st.caption("🏦 Smart Bank Management System | Developed using Python & Streamlit")