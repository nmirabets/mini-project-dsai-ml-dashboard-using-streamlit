

### Frontend:

Pages:
- Home
- EDA
- Prediction

UI Components (EDA Page)
- A line plot of daily rentals by each store in 2005
    - SQL Query
    - Streamlit components
- A bar plot with the total benefit by each store
    - SQL Query
    - Streamlit components
- A dataframe with the top five most rented movies by each store in 2005. Hint: use `st.dataframe(df)`
    - SQL Query
    - Streamlit components
- Prediction component

### Backend:
- Function to Fetch Sakila data: get_data(query): -> df
- Prediction engine predict_movies(movie_description) -> movie_predictions_df