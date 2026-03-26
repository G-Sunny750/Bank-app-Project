import streamlit as st

# -------------------------------
# Business Logic (Your Class)
# -------------------------------
class BankApplication:
    bank_name = "SBI"

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"Transaction Successful! Collected {amount}. Balance left: {self.balance}"
        else:
            return "Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited {amount}. Total balance: {self.balance}"

    def update_mob_num(self, new_num):
        self.mobile_number = new_num
        return f"Mobile number updated: {self.mobile_number}"

    def check_balance(self):
        return f"Total Account Balance: {self.balance}"


# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🏦 Bank Application")

# Initialize session state
if "account" not in st.session_state:
    st.session_state.account = None

# -------------------------------
# Create Account
# -------------------------------
st.header("Create Account")

name = st.text_input("Name")
account_number = st.text_input("Account Number")
age = st.number_input("Age", min_value=1, step=1)
mobile_number = st.text_input("Mobile Number")
balance = st.number_input("Initial Balance", min_value=0)

if st.button("Create Account"):
    st.session_state.account = BankApplication(
        name, account_number, age, mobile_number, balance
    )
    st.success("Account created successfully!")

# -------------------------------
# Operations
# -------------------------------
if st.session_state.account:
    acc = st.session_state.account

    st.header("Account Operations")

    option = st.selectbox(
        "Choose Operation",
        ["Deposit", "Withdraw", "Check Balance", "Update Mobile Number"]
    )

    if option == "Deposit":
        amount = st.number_input("Enter amount to deposit", min_value=0)
        if st.button("Deposit"):
            result = acc.deposit(amount)
            st.success(result)

    elif option == "Withdraw":
        amount = st.number_input("Enter amount to withdraw", min_value=0)
        if st.button("Withdraw"):
            result = acc.withdraw(amount)
            st.success(result)

    elif option == "Check Balance":
        if st.button("Check"):
            st.info(acc.check_balance())

    elif option == "Update Mobile Number":
        new_num = st.text_input("Enter new mobile number")
        if st.button("Update"):
            result = acc.update_mob_num(new_num)
            st.success(result)