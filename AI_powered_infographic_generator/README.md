# FLAI-project

This project consists of a **Backend** (FastAPI, PostgreSQL) and a **Frontend** (React, Vite, TypeScript).

---

## Prerequisites

Before you begin, make sure you have the following installed on your system:

- [Node.js](https://nodejs.org/) (for the frontend)
- [Anaconda](https://www.anaconda.com/products/distribution) (for Python environment management)
- [PostgreSQL](https://www.postgresql.org/download/) (for the database)

---

## BACKEND SETUP

### 1️⃣ Create and Activate the Conda Environment

```sh
conda create --name flai_env python=3.10
conda activate flai_env
```

### 2️⃣ Install Dependencies

Navigate to the `Backend` directory and run:

```sh
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables

Create a `.env` file in the `Backend` directory and add the following environment variables:

```
DATABASE_URL=postgresql://your_user:your_password@localhost/flood_story_db
SECRET_KEY=your_secret_key
OPENAI_API_KEY=your_openai_api_key
```

> **Note:**  
> - Remove any spaces around `=`.
> - URL-encode special characters in your password (e.g., `!` as `%21`).

### 4️⃣ Database Setup

Run the following commands in PostgreSQL:

```sql
CREATE DATABASE flood_story_db;
CREATE USER your_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE flood_story_db TO your_user;
```

### 5️⃣ Run the FastAPI Server

From the `Backend` directory, execute:

```sh
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

---

## FRONTEND SETUP

### 1️⃣ Install Dependencies

Navigate to the `Frontend` directory and run:

```sh
npm install
```

### 2️⃣ Configure Environment Variables

Create a `.env` file in the `Frontend` directory and add the following environment variables:

```
VITE_API_BASE_URL=http://localhost:8000 (Or where your backend is lcoated)
VITE_MAPBOX_TOKEN=your_mapbox_api_key
```

### 3️⃣ Run the Development Server

```sh
npm run dev
```

The app will be available at [http://localhost:5173](http://localhost:5173).

---

## Production Deployment

The current production version of the application is available at:  
**[http://20.83.176.95/login](http://20.83.176.95/login)**

---

## Additional Notes
- **Troubleshooting:**  
  Ensure all dependencies are installed and environment variables are set correctly.  
  If you encounter database connection errors, double-check your `.env` formatting and password encoding.  
  Restart your terminal or IDE after editing environment files.

---

## License

This project is provided for academic and research purposes.
