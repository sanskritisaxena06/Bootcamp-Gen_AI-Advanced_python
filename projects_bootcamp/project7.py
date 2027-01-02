import streamlit as st

st.set_page_config(page_title="Customer Support Chatbot", page_icon="🛒")
st.title("Project 7: Customer Support Chatbot")
st.write("A sample support chatbot for an online shopping website.")

products = {
    "wireless mouse": "Wireless Mouse — ₹699. Bluetooth/USB receiver, one-year sample warranty.",
    "keyboard": "Keyboard — ₹1,299. USB keyboard with a compact design.",
    "headphones": "Headphones — ₹1,999. Wired over-ear headphones.",
}
orders = {
    "ORD1001": "Shipped. Expected delivery: 5 January 2027.",
    "ORD1002": "Processing. Your order is being prepared.",
    "ORD1003": "Delivered on 30 December 2026.",
}
responses = {
    "return": "Sample return policy: eligible unused products can be returned within 7 days of delivery. Check the actual seller policy before use.",
    "payment": "We accept UPI, debit/credit cards, net banking, and cash on delivery where available. Never share your PIN or OTP.",
    "help": "You can ask about products, order status, returns, or payment methods.",
}

if "support_chat" not in st.session_state:
    st.session_state.support_chat = [{"role": "assistant", "content": "Welcome! I can help with products, orders, returns, and payments."}]
for msg in st.session_state.support_chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("How can I help you?")
if prompt:
    text = prompt.lower().strip()
    if any(word in text for word in ["exit", "bye", "quit"]):
        answer = "Thank you for contacting support. Have a great day!"
    elif any(word in text for word in ["return", "refund"]):
        answer = responses["return"]
    elif any(word in text for word in ["payment", "pay", "upi", "card"]):
        answer = responses["payment"]
    elif "order" in text or "ord" in text:
        code = next((item for item in orders if item.lower() in text), None)
        answer = f"{code}: {orders[code]}" if code else "Please include your sample order ID, such as ORD1001, ORD1002, or ORD1003."
    else:
        product = next((name for name in products if name in text), None)
        answer = products[product] if product else responses["help"]
    st.session_state.support_chat.extend([
        {"role": "user", "content": prompt},
        {"role": "assistant", "content": answer},
    ])
    st.rerun()

if st.button("Clear conversation"):
    st.session_state.support_chat = [{"role": "assistant", "content": "Welcome! I can help with products, orders, returns, and payments."}]
    st.rerun()

with st.expander("Sample products and order IDs"):
    st.write("Products:", ", ".join(products.keys()))
    st.write("Order IDs:", ", ".join(orders.keys()))
