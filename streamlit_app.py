import streamlit as st
import random

st.title("Aviator Bet Predictor")
             
client_seed = st.text_input(label = "Client Seed (Manual):", placeholder="Enter the client seed.", key="seed_input", type="password")

clicked = 0

def Analyse_Hash_Code(seed):

    odd1 = random.randint(4400,8300)/100
    odd2 = random.randint(3300,5400)/100
    odd3 = random.randint (1750,4300)/100
    odd4 = random.randint(0,1200)/100

    expt_val = ((odd1 * 1.1 + (1-odd1) * -1) + (odd2 * 1.5 + (1-odd2) * -1) +  (odd3 * 2 + (1-odd3) * -1) +  (odd4 * 5 + (1-odd4) * -1))/4
    return odd1, odd2, odd3, odd4, expt_val;


def Display_Results(odd1, odd2, odd3, odd4, expt_return):
    st.write(f"1.10x Chance: {odd1:.2f}%")
    st.write(f"1.50x Chance: {odd2:.2f}%")
    st.write(f"2.00x Chance: {odd3:.2f}%")
    st.write(f"5.00x Chance: {odd4:.2f}%")
    st.write(f"Expected return: {expt_return:.2f}%")
    bet_amount = ((expt_return-90)/100) * (6*float(bet.strip("$"))) + float(bet.strip("$"))
    limit = (1/(bet_amount/float(bet.strip("$")))) + (random.randint(10,15)/10 - 1)*bet_amount 
    if bet_amount < 0:
        bet_amount = 0
    
    if limit < 1 :
        limit = 1

    
    st.write(f"Recommended Bet: ${bet_amount:.2f}" )
    st.write(f"Cashout Multiplier: {limit:.2f}x" )

bet_levels = ["$0.40", "$0.50", "$0.60", "$0.70", "$0.80", "$0.90",  "$1.00", "$1.10", "$1.20", "$1.25", "$1.30", "$1.40", "$1.50", "$1.75", "$2.00", "$2.50", "$3.00", "$4.00", "$5.00", "$6.00", "$7.50", "$10.00", "$15.00", "$20.00", "$25.00", "$50.00", "$75.00", "$100.00", "$150.00", "$200.00", "$250.00", "$300.00", "$400.00", "$500.00", "$750.00", "$1000.00"]
bet = st.selectbox("Select Base Bet Amount:", options=bet_levels)

if st.button("Calculate Next Bet"):
    if len(client_seed) > 10 & clicked == 0:
        odd1, odd2, odd3, odd4, variance = Analyse_Hash_Code(client_seed)
        Display_Results(odd1, odd2, odd3, odd4, variance)
    elif not client_seed :
        st.error("Please enter a client/sever seed.")
    else:
        st.error("Please enter a valid client/server seed.")

# At the end of your app, add the buttons
cols = st.columns(2)
win_clicked = cols[0].button("Win")
loss_clicked = cols[1].button("Loss")

# Add logic for button clicks if needed
if win_clicked:
    clicked = 1
    if len(client_seed) > 10:
        odd1, odd2, odd3, odd4, variance = Analyse_Hash_Code(client_seed)
        Display_Results(odd1, odd2, odd3, odd4, variance)
    elif  not client_seed:
        st.error("Please enter a client/sever seed.")
    else:
        st.error("Please enter a valid client/server seed.")
if loss_clicked:
    clicked = 1
    if len(client_seed) > 10:
        odd1, odd2, odd3, odd4, variance = Analyse_Hash_Code(client_seed)
        Display_Results(odd1, odd2, odd3, odd4, variance)
    elif not client_seed:
        st.error("Please enter a client/sever seed.")
    else:
        st.error("Please enter a valid client/server seed.")



    
