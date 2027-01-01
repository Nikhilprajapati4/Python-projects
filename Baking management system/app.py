
import streamlit as st
from Bank import Bank
from modifiaction import ModifyAccountDetails
from Transaction import Transaction
import io
from contextlib import redirect_stdout

# Initialize classes
bank = Bank()
transaction = Transaction()
modify_account = ModifyAccountDetails()

# Page configuration
st.set_page_config(
    page_title="BANK OF PY",
    page_icon="🏦",
    layout="centered"
)

# Custom heading
st.title("🏦 BANK OF PY")
st.subheader("Your Trusted Banking Partner")

st.divider()

# Sidebar menu
choice = st.sidebar.selectbox(
    "Select Banking Operation",
    [
        "Open New Account",
        "Deposit Money",
        "Withdraw Money",
        "Check Balance",
        "Modify Account Details"
    ]
)

# Function to display existing class print messages
def show_output(function, *args):
    output = io.StringIO()

    with redirect_stdout(output):
        function(*args)

    message = output.getvalue()

    if message:
        st.info(message)
    else:
        st.success("Operation completed!")


# 1. Open Account
if choice == "Open New Account":

    st.header("📝 Open New Account")

    with st.form("open_account_form"):

        account_no = st.text_input("Account Number")
        name = st.text_input("Full Name")
        father_name = st.text_input("Father's Name")
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        address = st.text_area("Address")
        phone_number = st.text_input("Phone Number")

        submit = st.form_submit_button("Open Account")

        if submit:

            if not all([
                account_no.strip(),
                name.strip(),
                father_name.strip(),
                address.strip(),
                phone_number.strip()
            ]):
                st.warning("Please fill all the fields.")

            else:
                show_output(
                    bank.open_account,
                    account_no,
                    name,
                    father_name,
                    age,
                    address,
                    phone_number
                )


# 2. Deposit Money
elif choice == "Deposit Money":

    st.header("💰 Deposit Money")

    with st.form("deposit_form"):

        account_no = st.text_input("Account Number")
        amount = st.number_input(
            "Deposit Amount",
            min_value=0.0,
            step=100.0
        )

        submit = st.form_submit_button("Deposit")

        if submit:

            if not account_no.strip():
                st.warning("Enter account number.")

            elif amount <= 0:
                st.warning("Enter a valid amount.")

            else:
                show_output(
                    transaction.deposit,
                    account_no,
                    amount
                )


# 3. Withdraw Money
elif choice == "Withdraw Money":

    st.header("💸 Withdraw Money")

    with st.form("withdraw_form"):

        account_no = st.text_input("Account Number")
        amount = st.number_input(
            "Withdrawal Amount",
            min_value=0.0,
            step=100.0
        )

        submit = st.form_submit_button("Withdraw")

        if submit:

            if not account_no.strip():
                st.warning("Enter account number.")

            elif amount <= 0:
                st.warning("Enter a valid amount.")

            else:
                show_output(
                    transaction.withdraw,
                    account_no,
                    amount
                )


# 4. Check Balance
elif choice == "Check Balance":

    st.header("💳 Check Account Balance")

    with st.form("balance_form"):

        account_no = st.text_input("Account Number")

        submit = st.form_submit_button("Check Balance")

        if submit:

            if not account_no.strip():
                st.warning("Enter account number.")

            else:
                show_output(
                    bank.check_balance,
                    account_no
                )


# 5. Modify Account Details
elif choice == "Modify Account Details":

    st.header("✏️ Modify Account Details")

    account_no = st.text_input("Enter Account Number")

    if st.button("Find Account"):

        data = bank.load_accounts()

        if account_no in data:
            st.session_state["modify_account"] = account_no
            st.success("Account found!")

        else:
            st.error("Account not found!")

    if st.session_state.get("modify_account"):

        account_no = st.session_state["modify_account"]
        data = bank.load_accounts()
        details = data[account_no]

        st.write("### Current Account Details")

        st.write("Name:", details["Name"])
        st.write("Father Name:", details["Father Name"])
        st.write("Address:", details["Address"])
        st.write("Phone:", details["Phone Number"])

        field = st.selectbox(
            "Select field to modify",
            ["Name", "Father Name", "Address", "Phone Number"]
        )

        new_value = st.text_input("Enter new value")

        if st.button("Update Details"):

            if new_value.strip():

                details[field] = new_value.strip()
                bank.save_accounts(data)

                st.success(f"{field} updated successfully!")

            else:
                st.warning("Please enter a new value.")
