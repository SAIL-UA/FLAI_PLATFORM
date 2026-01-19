# Backend Setup Instructions

## 1. Configure the .env File

Create a `.env` file in the Backend directory with the following content (replace values as needed):
```
DATABASE_URL=postgresql://username:password%21@localhost/flood_story_db
SECRET_KEY=your_secret_key
OPENAI_API_KEY=your_openai_api_key
```

> **Note:**  
> - Remove any spaces around `=`.

## 2. Create and Activate the Conda Environment

```sh
conda create --name flai_env python=3.10
conda activate flai_env
```

## 3. Install Dependencies and Run the Server

Use the following commands to set up and run the Backend:

1. Install all dependencies (make sure you navigate to the Backend directory to run this command):
   ```
   pip install -r requirements.txt 

   Note: The uvloop dependency is not compatible with Windows operating systems. To run on a Windows OS, comment out the uvloop dependency within the requirements.txt file.
   ```

2. Run the FastAPI server:
   ```
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```



