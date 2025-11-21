# Project Setup Instructions

## 1. Create and Activate a Virtual Environment

```
python3 -m venv myenv
source myenv/bin/activate
```

## 2. Install Required Packages

```
pip install uvicorn fastapi supabase postgres python-dotenv jinja2 python-multipart
```

## 3. Running the FastAPI App

To start the FastAPI server with Uvicorn, run:

```
uvicorn main:app --reload
```

## 4. Connecting to PostgreSQL

If you want to run the PostgreSQL connection script:

```
python connect_postgres.py
```

## 5. Inside the .env

Inside the .env add the DATABASE_URL, SUPABASE_URL, SUPABASE_KEY. 

```
The supabase key should be the anon key. But if the table has RDS enabled, then in db settings you need to copy the secret key and replace it in the .env file.
```
Make sure to configure and start the PostgreSQL service as needed.
