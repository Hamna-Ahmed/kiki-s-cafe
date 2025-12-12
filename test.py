import streamlit as st

st.title("Welcome to Kiki's cafe")
st.header("Order whenever ,where ever you want<3")
st.subheader("Today's bestsellers")
st.text("*Moonlit jasemine cup\n*Blossom Breeze Tea\n*Cotton Candy Cloud Fizz\n*Honey Bear Croissant\n*Fluffy Cloud Waffles\n*Peach Petal Iced Tea\n*Matcha Meadow")
name=st.text_input("Enter your name:")
order=st.text_input("Place your order:")
option=st.selectbox("Choose your option:" ,("Pickup" , "Delivery"))
if option=="Delivery":
    address=st.text_input("Enter your address:")
button=st.button("Done")
if button:
    st.markdown(f"""
            Your name : {name}
            \nYour order : {order}""")
    st.write("Your order will be ready in a few minutes!")


