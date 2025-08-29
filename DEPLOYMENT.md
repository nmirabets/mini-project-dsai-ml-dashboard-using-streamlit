# Deployment Guide for Streamlit Movie Recommender

This guide explains how to deploy your Streamlit application to Streamlit Cloud with proper secrets management.

## Streamlit Secrets Configuration

Your application is now configured to work with both local development (.env files) and deployment (Streamlit secrets).

### Local Development Setup

1. Copy the secrets template:
   ```bash
   cp .streamlit/secrets.example.toml .streamlit/secrets.toml
   ```

2. Fill in your actual values in `.streamlit/secrets.toml`:
   ```toml
   # Local MySQL Database Configuration
   DB_PASSWORD = "your_actual_mysql_password"
   
   # Supabase PostgreSQL Database Configuration
   SUPABASE_CONNECTION_STRING = "postgresql://postgres:your_password@your_host:5432/postgres"
   SUPABASE_DB_URL = "your_actual_supabase_host:5432/postgres"
   SUPABASE_DB_PASSWORD = "your_actual_supabase_password"
   ```

### Streamlit Cloud Deployment

1. **Push your code to GitHub** (secrets.toml will be automatically ignored):
   ```bash
   git add .
   git commit -m "Add Streamlit secrets configuration for deployment"
   git push origin main
   ```

2. **Deploy to Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub repository
   - Select the main branch and specify `🏠_Home.py` as the main file

3. **Configure Secrets in Streamlit Cloud**:
   - In your Streamlit Cloud app settings, go to "Secrets"
   - Copy the contents of your local `.streamlit/secrets.toml` file
   - Paste and save the secrets in the Streamlit Cloud interface

## Environment Variables Used

The application uses the following environment variables:

- `DB_PASSWORD`: Password for local MySQL database
- `SUPABASE_CONNECTION_STRING`: Full PostgreSQL connection string for Supabase
- `SUPABASE_DB_URL`: Supabase database URL (host:port/database)
- `SUPABASE_DB_PASSWORD`: Password for Supabase database

## How It Works

The `get_env_var()` function in `backend.py` handles the environment variable retrieval:

1. **In production (Streamlit Cloud)**: Reads from `st.secrets`
2. **In local development**: Falls back to `.env` files or system environment variables

This approach ensures your application works seamlessly in both environments without code changes.

## Security Notes

- ✅ `.streamlit/secrets.toml` is automatically ignored by git
- ✅ `.env` files are ignored by git
- ✅ `secrets.example.toml` is tracked for reference
- ✅ Only non-sensitive template files are committed to version control

## Troubleshooting

### Common Issues

1. **Missing secrets error**: Ensure all required variables are set in Streamlit Cloud secrets
2. **Database connection error**: Verify your connection strings and credentials
3. **Import error**: Make sure all dependencies in `requirements.txt` are correctly specified

### Local Testing

To test secrets locally:
```bash
streamlit run 🏠_Home.py
```

The application will automatically use your local `.streamlit/secrets.toml` file.
