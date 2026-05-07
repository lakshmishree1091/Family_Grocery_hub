import streamlit as st
import pandas as pd
import os
import shutil
from datetime import datetime

# --- CONFIGURATION ---
st.set_page_config(page_title="Family Grocery Hub", layout="wide")

st.title("Family Grocery & Budget Hub")

# File paths on your Linux drive
SAVE_FILE = "permanent_inventory.csv"
BACKUP_FILE = "inventory_backup.csv"

# --- 1. DATA PERSISTENCE LOGIC (OS & PANDAS) ---
# If the app restarts, look for the file on the Linux drive first
if 'my_list' not in st.session_state:
    if os.path.exists(SAVE_FILE):
        # Load existing data from the CSV file
        st.session_state.my_list = pd.read_csv(SAVE_FILE).to_dict('records')
    else:
        # Start with an empty list if no file exists
        st.session_state.my_list = []

# --- 2. INPUT SECTION ---
with st.expander("Add or Update Item"):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        item = st.text_input("Item Name")
        unit = st.selectbox("Unit", ["kg", "grams", "L", "ml", "pcs"])
        
    with col2:
        qty_at_home = st.number_input("Quantity at Home", min_value=0.0, step=0.1)
        qty_to_buy = st.number_input("Quantity to Buy", min_value=0.0, step=0.1)
        
    with col3:
        price = st.number_input("Estimated Price (€)", min_value=0.0)
        expiry = st.date_input("Expiry Date")

    if st.button("Save to Inventory"):
        if item:
            # Create the data record
            new_entry = {
                "Item": item,
                "At Home": f"{qty_at_home} {unit}",
                "To Buy": f"{qty_to_buy} {unit}",
                "Price": price,
                "Expiry": expiry.strftime("%Y-%m-%d")
            }
            st.session_state.my_list.append(new_entry)
            
            # --- SAVE TO DISK ---
            df = pd.DataFrame(st.session_state.my_list)
            df.to_csv(SAVE_FILE, index=False)
            
            # --- 3. BACKUP LOGIC (SHUTIL) ---
            # Immediately create a redundant copy for security
            shutil.copy(SAVE_FILE, BACKUP_FILE)
            
            st.success(f"Successfully saved {item} and created a backup on Linux!")
            st.rerun()

# --- 4. DISPLAY & BUDGET SECTION ---
st.subheader("Current Inventory & Shopping List")

if st.session_state.my_list:
    df_display = pd.DataFrame(st.session_state.my_list)
    
    # Calculate Budget
    total_budget = df_display["Price"].sum()
    st.metric("Total Estimated Budget", f"€{total_budget:.2f}")
    
    # Display the Table
    st.table(df_display)
    
    # --- 5. DATA SANITIZATION (OS) ---
    if st.button("lear All Data"):
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
        if os.path.exists(BACKUP_FILE):
            os.remove(BACKUP_FILE)
        st.session_state.my_list = []
        st.success("All data and backups cleared from Linux.")
        st.rerun()
else:
    st.info("Your list is empty. Add an item above to start planning!")

# --- 6. SECURITY FOOTER ---
st.markdown("---")
st.caption("Security Note: This app uses local file persistence and SHUTIL redundancy for data availability.")


