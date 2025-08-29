
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text

db_connection_string = st.secrets["SUPABASE_CONNECTION_STRING"]

# Define the get_data_df tool python function (Local MySQL)
def get_data_df(sql_query):
    """
    Fetch data from local MySQL Sakila database
    """
    # Create SQL engine
    engine = create_engine(db_connection_string)
    # Execute query and create dataframe
    with engine.connect() as connection:    
        sql_query = text(sql_query)
        result = connection.execute(sql_query)
        df = pd.DataFrame(result.all())
        return sql_query, df

# Define the get_supabase_data_df function (Supabase PostgreSQL)
@st.cache_data
def get_supabase_data_df(sql_query):
    """
    Fetch data from Supabase PostgreSQL Sakila database
    
    Args:
        sql_query (str): SQL query to execute
        
    Returns:
        tuple: (sql_query, dataframe) - The executed query and resulting pandas DataFrame
        
    Example:
        query = "SELECT * FROM film LIMIT 10"
        sql, df = get_supabase_data_df(query)
    """
    try:
        # Create SQL engine
        engine = create_engine(db_connection_string)
        
        # Execute query and create dataframe
        with engine.connect() as connection:
            sql_query_obj = text(sql_query)
            result = connection.execute(sql_query_obj)
            
            # Get column names from the result
            column_names = result.keys()
            
            # Fetch all results
            rows = result.fetchall()
            
            # Create DataFrame with proper column names
            df = pd.DataFrame(rows, columns=column_names)
            
            return sql_query, df
            
    except Exception as e:
        st.error(f"Database connection error: {str(e)}")
        return sql_query, pd.DataFrame()  # Return empty DataFrame on error


# Prediction engine predict_movies(movie_description) -> movie_predictions_df