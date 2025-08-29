import streamlit as st

def main():
    st.title("Movie Recommender System")

    st.divider()

    with st.expander("Project description"):
        st.write("Description goes here")


    st.divider()

if __name__ == "__main__":
    main()