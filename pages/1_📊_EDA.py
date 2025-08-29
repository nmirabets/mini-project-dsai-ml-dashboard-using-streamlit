import streamlit as st
from components import most_rented_movies_by_store_df, daily_rentals_by_store

st.title("📊 EDA")

# New daily rentals visualization
daily_rentals_by_store()

# Most rented movies by store
most_rented_movies_by_store_df()

