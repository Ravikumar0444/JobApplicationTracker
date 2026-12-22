# CareerTrack frontend

Plain HTML, CSS and JavaScript frontend for the FastAPI JobApplicationTracker backend.

## Run

1. Start the backend from the project root:
   `uvicorn main:app --reload`
2. Install/run a static server from the `frontend` folder, for example:
   `python -m http.server 5500`
3. Open `http://127.0.0.1:5500`.

Do not open `index.html` directly with `file://`.

## API configuration

The frontend expects FastAPI at `http://127.0.0.1:8000`. Change `API_BASE` at the top of `app.js` if needed.

Implemented endpoints:
- `POST /auth/register` (JSON)
- `POST /auth/login` (OAuth2 form data: username/password)
- `GET /applications/my-profile`
- `GET /applications/`
- `POST /applications/application`
- `PUT /applications/application/{id}`
- `DELETE /applications/application/{id}`

## Important: enable CORS in `main.py`

If the frontend runs on port 5500 and backend on 8000, add this to `main.py` after creating `app`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Restart FastAPI after changing `main.py`.

## Backend model scope

The current repository's Application model contains company_name, job_role, status and application_date. The UI only sends these fields; it does not invent salary, location or interview-date fields that are not in the backend schema.
