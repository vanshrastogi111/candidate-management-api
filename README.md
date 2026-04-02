# Candidate Management API

A simple REST API built with **FastAPI** to manage candidates for a recruitment system.

## Tech Stack

- Python
- FastAPI
- Pydantic (validation)
- Uvicorn (server)

## Features

- Add new candidates
- View all candidates
- Filter candidates by status
- Update candidate status

## Setup

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi "uvicorn[standard]" "pydantic[email]"

# Run the server
uvicorn main:app --reload
```

Server runs at `http://127.0.0.1:8000`

## API Endpoints

### Create a candidate
```
POST /candidates
```
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "skill": "Python",
  "status": "applied"
}
```

### Get all candidates
```
GET /candidates
```

### Filter by status
```
GET /candidates?status=interview
```

### Update candidate status
```
PUT /candidates/{id}/status
```
```json
{
  "status": "interview"
}
```

**Valid status values:** `applied` · `interview` · `selected` · `rejected`

## Interactive Docs

FastAPI provides auto-generated docs at:

```
http://127.0.0.1:8000/docs
```
