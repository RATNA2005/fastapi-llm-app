# FastAPI LLM App 🚀

A simple FastAPI-based application that uses an LLM to perform text processing tasks such as:

- 📝 Text Summarization
- 🌍 Text Translation
- ✨ Text Rewriting with different tones

## Features

- FastAPI backend
- Structured request validation using Pydantic
- Modular prompt templates
- Environment variable support using `.env`
- JSON responses
- Easy to extend with additional LLM capabilities

## Project Structure

```
fastapi-llm-app/
│
├── app.py                 # Main FastAPI application
├── llm_client.py          # LLM API interaction logic
├── prompt.py              # Prompt templates
├── requirements.txt
├── .env                   # API keys (not uploaded)
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RATNA2005/fastapi-llm-app.git
cd fastapi-llm-app
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Add your API key:

```env
GROQ_API_KEY=your_api_key_here
```

## Run the Application

```bash
uvicorn app:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

Interactive API docs:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Home

```http
GET /
```

### Summarize Text

```http
POST /summarize
```

Request:

```json
{
  "text": "Your text here"
}
```

### Translate Text

```http
POST /translate
```

Request:

```json
{
  "text": "Hello",
  "language": "French"
}
```

### Rewrite Text

```http
POST /rewrite
```

Request:

```json
{
  "text": "I am happy.",
  "tone": "Formal"
}
```

## Technologies Used

- Python
- FastAPI
- Pydantic
- Groq API
- dotenv

## Author

Ratna Khanna

GitHub: https://github.com/RATNA2005
=======
# FastAPI LLM App 🚀

A simple FastAPI-based application that uses an LLM to perform text processing tasks such as:

- 📝 Text Summarization
- 🌍 Text Translation
- ✨ Text Rewriting with different tones

## Features

- FastAPI backend
- Structured request validation using Pydantic
- Modular prompt templates
- Environment variable support using `.env`
- JSON responses
- Easy to extend with additional LLM capabilities

## Project Structure

```
fastapi-llm-app/
│
├── app.py                 # Main FastAPI application
├── llm_client.py          # LLM API interaction logic
├── prompt.py              # Prompt templates
├── requirements.txt
├── .env                   # API keys (not uploaded)
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RATNA2005/fastapi-llm-app.git
cd fastapi-llm-app
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Add your API key:

```env
GROQ_API_KEY=your_api_key_here
```

## Run the Application

```bash
uvicorn app:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

Interactive API docs:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Home

```http
GET /
```

### Summarize Text

```http
POST /summarize
```

Request:

```json
{
  "text": "Your text here"
}
```

### Translate Text

```http
POST /translate
```

Request:

```json
{
  "text": "Hello",
  "language": "French"
}
```

### Rewrite Text

```http
POST /rewrite
```

Request:

```json
{
  "text": "I am happy.",
  "tone": "Formal"
}
```

## Technologies Used

- Python
- FastAPI
- Pydantic
- Groq API
- dotenv

## Author

Ratna Khanna

GitHub: https://github.com/RATNA2005
>>>>>>> 8734343 (Add exception handling for FastAPI and Groq client)
