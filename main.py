import streamlit as st
import database
import sqlite3 as sql
import pandas as p

database.initialize()

st.title("Budget Tracker by SmashedFrenzy16")

#st.header("Budget Tracker")

st.sidebar.header("Expenses")

with st.sidebar.form("Add Entry"):

    date = st.text_input("Enter in the date here: ")
    e = st.text_input("Enter in the expense here: ")
    cat = st.selectbox("Select a category:", ["Food", "Transport", "Utilities", "Entertainment", "Other"])
    desc = st.text_input("Enter in the description here: ", width="stretch")
    submit_button = st.form_submit_button("Add Entry")

    if submit_button:

        data = (date, e, cat, desc)

        if date and e and cat and desc:

            try:
                database.add_entry(date, float(e), cat, desc)

                st.success(f"Entry added! Date: {date} | Expense: {e} | Category: {cat} | Description: {desc}")
            
            except ValueError:
                st.error("Please enter a valid number for the expense.")
            
            except Exception as e:
                st.error(f"The following error occurred: {e}")

        else:

            st.error("Fill in all the fields to add a valid entry.")

      

#for i in database.fetch_entries():

#    st.write(i)

st.header("Total Expenses Summary", divider="red")

count = 0

with st.expander("Expand"):
    for i in database.fetch_entries():

        for j in i:

            if count == 1:
                st.write(f"{j}: ")

            elif count == 2:
                st.markdown(f"- Cost: ₨ {j}")
            
            elif count == 3:
                st.markdown(f"- Category: {j}")
            
            elif count == 4:
                st.markdown(f"- Description: {j}")

            count += 1
        
        count = 0

        
st.header("Total Expenses Graph", divider="blue")

#st.write(database.fetch_prices())

cat_totals = database.fetch_prices()

if cat_totals:
    frame = p.DataFrame(cat_totals, columns=["Category", "Expenses (₨)"])
    st.bar_chart(data = frame["Category"])

st.header("Monthly Expenses Summary", divider="red")

count = 0
with st.expander("Expand"):

    for i in database.fetch_prices_current_month():

        for j in i:
            st.write(i)

            if count == 1:
                st.write(f"{j}: ")

            elif count == 2:
                st.markdown(f"- Cost: ₨ {j}")
            
            elif count == 3:
                st.markdown(f"- Category: {j}")
            
            elif count == 4:
                st.markdown(f"- Description: {j}")

            count += 1
        
        count = 0

        
st.header("Monthly Expenses Graph", divider="blue")

#st.write(database.fetch_prices())

cat_totals = database.fetch_prices_current_month()

if cat_totals:
    frame = p.DataFrame(cat_totals, columns=["Category", "Expenses (₨)"])
    st.bar_chart(data = frame["Category"])

    
#st.bar_chart(data = database.fetch_prices(), y_label="Expenses (₨)")

#st.write(database.fetch_entries())
