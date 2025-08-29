import streamlit as st
from backend import get_data_df, get_supabase_data_df

# A dataframe with the top five most rented movies by each store in 2005. 
def most_rented_movies_by_store_df():
    sql_query = """
        WITH rental_counts AS (
            SELECT 
                s.store_id,
                f.film_id,
                f.title,
                COUNT(r.rental_id) as rental_count,
                ROW_NUMBER() OVER (PARTITION BY s.store_id ORDER BY COUNT(r.rental_id) DESC) as rank_num
            FROM rental r
            JOIN inventory i ON r.inventory_id = i.inventory_id
            JOIN film f ON i.film_id = f.film_id
            JOIN store s ON i.store_id = s.store_id
            WHERE EXTRACT(YEAR FROM r.rental_date) = 2005
            GROUP BY s.store_id, f.film_id, f.title
        )
        SELECT 
            store_id,
            film_id,
            title,
            rental_count
        FROM rental_counts
        WHERE rank_num <= 5
        ORDER BY store_id, rank_num;
    """
    _, df = get_supabase_data_df(sql_query)
    st.header("Top 5 Most Rented Movies by Store")
    st.dataframe(df)


# A line plot of daily rentals by each store in 2005
def daily_rentals_by_store():
    sql_query = """
        SELECT 
            DATE(r.rental_date) as rental_day,
            s.store_id,
            COUNT(r.rental_id) as daily_rentals
        FROM rental r
        JOIN inventory i ON r.inventory_id = i.inventory_id
        JOIN store s ON i.store_id = s.store_id
        WHERE EXTRACT(YEAR FROM r.rental_date) = 2005
        GROUP BY DATE(r.rental_date), s.store_id
        ORDER BY rental_day, s.store_id;
    """
    _, df = get_supabase_data_df(sql_query)
    
    # If columns don't have names, assign them manually
    if len(df.columns) == 3:
        df.columns = ['rental_day', 'store_id', 'daily_rentals']
    
    # Pivot the data to have stores as columns
    pivot_df = df.pivot(index='rental_day', columns='store_id', values='daily_rentals')
    pivot_df.columns = [f'Store {col}' for col in pivot_df.columns]
    
    # Fill any missing values with 0
    pivot_df = pivot_df.fillna(0)
    
    st.subheader("Daily Rentals by Store in 2005")
    st.line_chart(pivot_df)
    
    # Optional: Show some statistics
    with st.expander("📈 Daily Rental Statistics"):
        st.write("**Average Daily Rentals per Store:**")
        for col in pivot_df.columns:
            avg_rentals = pivot_df[col].mean()
            st.write(f"- {col}: {avg_rentals:.2f} rentals/day")