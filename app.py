import streamlit as st
from streamlit_server_state import server_state, server_state_lock
import time

st.set_page_config(page_title="IPL Mega Auction 2026", layout="centered")

# --- SHARED ENGINE ---
with server_state_lock["mega_draft"]:
    if "live" not in server_state:
        server_state.live = {
            "p_idx": 0, "curr_bid": 2.0, "bidder": "None", "timer": 15,
            "budgets": {"Ayodhya Strikers": 125.0, "Lucknow Giants": 125.0},
            "scores": {"Ayodhya Strikers": 0, "Lucknow Giants": 0},
            "squads": {"Ayodhya Strikers": [], "Lucknow Giants": []}
        }

# CUSTOM PLAYER DATABASE (Ratings & Photos)
players = [
    {"name": "Jasprit Bumrah", "role": "Bowler", "rating": 10, "img": "https://img.cricketnmore.com/assets/uploads/cricket_players/profile_img/jasprit-bumrah-profile.jpg"},
    {"name": "Virat Kohli", "role": "Batter", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/vko_1.png"},
    {"name": "Rashid Khan", "role": "Spinner", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/rsk_1.png"},
    {"name": "Rinku Singh", "role": "Finisher", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/ris_1.png"},
    {"name": "Abhishek Sharma", "role": "Opener", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/abs_1.png"},
    {"name": "Matheesha Pathirana", "role": "Bowler", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/map_1.png"},
    {"name": "Klaasen", "role": "Batter", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/klp_1.png"},
    {"name": "Travis Head", "role": "Opener", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/trh_1.png"},
    {"name": "Narine", "role": "All-Rounder", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/sun_1.png"},
    {"name": "Stoinis", "role": "All-Rounder", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/mas_1.png"},
    {"name": "Avesh Khan", "role": "Bowler", "rating": 7, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/avk_1.png"},
    {"name": "Samson", "role": "WK/Batter", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/sas_1.png"},
    {"name": "Gaikwad", "role": "Batter", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/rug_1.png"},
    {"name": "Kuldeep Yadav", "role": "Spinner", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/kuy_1.png"},
    {"name": "Miller", "role": "Finisher", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/dam_1.png"},
    {"name": "Shami", "role": "Bowler", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/mos_1.png"},
    {"name": "Axar Patel", "role": "All-Rounder", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/axp_1.png"},
    {"name": "Jaiswal", "role": "Opener", "rating": 9, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/yaj_1.png"},
    {"name": "Chahal", "role": "Spinner", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/yuc_1.png"},
    {"name": "Rabada", "role": "Bowler", "rating": 8, "img": "https://img1.hscicdn.com/image/upload/f_auto,t_ds_square_w_320,q_50/ipl/photos/2023/kar_1.png"}
]

# --- UI SETUP ---
st.title("🏆 IPL Mega Auction 2026")
side = st.radio("Select Team:", ["Ayodhya Strikers", "Lucknow Giants"], horizontal=True)

# Live Table Sidebar
st.sidebar.header("📊 Live Standings")
opp_side = "Lucknow Giants" if side == "Ayodhya Strikers" else "Ayodhya Strikers"
st.sidebar.metric(f"{side} Budget", f"₹{server_state.live['budgets'][side]:.1f} Cr")
st.sidebar.metric(f"Power Score", f"{server_state.live['scores'][side]} pts")
st.sidebar.write("---")
st.sidebar.write(f"**{opp_side} Budget:** ₹{server_state.live['budgets'][opp_side]:.1f} Cr")

# --- AUCTION MAIN ---
if server_state.live["p_idx"] < len(players):
    p = players[server_state.live["p_idx"]]
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(p["img"], caption=p["name"], width=130)
    with col2:
        st.subheader(p["name"])
        st.info(f"Role: {p['role']} | Rating: {p['rating']} pts")
        st.metric("Current Bid", f"₹{server_state.live['curr_bid']:.1f} Cr", f"By: {server_state.live['bidder']}")
        
    t_spot = st.empty()
    
    # Bid Button
    next_price = server_state.live["curr_bid"] + 0.5
    if server_state.live["budgets"][side] >= next_price:
        if st.button(f"Bid ₹{next_price} Cr"):
            with server_state_lock["mega_draft"]:
                server_state.live["curr_bid"] = next_price
                server_state.live["bidder"] = side
                server_state.live["timer"] = 15
            st.rerun()
    else:
        st.error("Insufficient Budget!")

    # Live Timer Sync
    while server_state.live["timer"] > 0:
        t_spot.metric("⏱️ Timer", f"{server_state.live['timer']}s")
        time.sleep(1)
        with server_state_lock["mega_draft"]:
            server_state.live["timer"] -= 1
        st.rerun()

    # Sold Handler
    if server_state.live["timer"] <= 0:
        final_winner = server_state.live["bidder"]
        if final_winner != "None":
            st.success(f"🎊 SOLD to {final_winner}")
            if st.button("Confirm & Next"):
                with server_state_lock["mega_draft"]:
                    server_state.live["budgets"][final_winner] -= server_state.live["curr_bid"]
                    server_state.live["scores"][final_winner] += p["rating"]
                    server_state.live["squads"][final_winner].append(p["name"])
                    # Reset
                    server_state.live["p_idx"] += 1
                    server_state.live["curr_bid"] = 2.0
                    server_state.live["bidder"] = "None"
                    server_state.live["timer"] = 15
                st.rerun()
        else:
            if st.button("Unsold - Skip"):
                with server_state_lock["mega_draft"]:
                    server_state.live["p_idx"] += 1
                    server_state.live["timer"] = 15
                st.rerun()
else:
    # --- AUCTION END: WINNER DECISION ---
    st.balloons()
    st.header("🏆 AUCTION COMPLETE!")
    
    ayodhya_score = server_state.live["scores"]["Ayodhya Strikers"]
    lucknow_score = server_state.live["scores"]["Lucknow Giants"]
    
    win_team = max(server_state.live["scores"], key=server_state.live["scores"].get)
    st.title(f"🎉 THE MOST POWERFUL TEAM: {win_team}")
    
    col1, col2 = st.columns(2)
    col1.subheader(f"Ayodhya Strikers")
    col1.write(f"Score: {ayodhya_score} pts")
    for player in server_state.live["squads"]["Ayodhya Strikers"]:
        col1.caption(f"• {player}")
        
    col2.subheader(f"Lucknow Giants")
    col2.write(f"Score: {lucknow_score} pts")
    for player in server_state.live["squads"]["Lucknow Giants"]:
        col2.caption(f"• {player}")
      
