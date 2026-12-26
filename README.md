# CareerTrack – Job Application Tracker

A web-based Job Application Tracker that helps users manage and organize their job applications in one place. Users can register, log in securely, track application statuses, search and filter applications, and manage their job application history.

## 🚀 Features

### 1. User Authentication
- User registration with username, email, and password.
- Secure password hashing using bcrypt.
- User login with JWT authentication.
- Token-based authorization for protected endpoints.
- Each user can access only their own applications.

### 2. Application Management (CRUD)
- Add new job applications.
- View all saved applications.
- Update existing application details.
- Delete applications.
- View individual application details.

### 3. Application Tracking
Track applications using different statuses:

- Applied
- Online Assessment
- Interview
- Offer
- Rejected

### 4. Search, Filter & Sort
- Search applications by company name.
- Filter applications by job status.
- Search by job role.
- Sort applications by application date (ascending or descending).

### 5. User Dashboard
- View and manage your job applications.
- Access application information through a user-specific account.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Database |
| SQLAlchemy | ORM |
| Pydantic | Data validation |
| JWT | Authentication |
| Bcrypt | Password hashing |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Uvicorn | ASGI server |

## 📂 Project Structure

```text
JobApplicationTracker/
│
├── database/
│   ├── database.py
│   └── models.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── routers/
│   ├── auth.py
│   └── applications.py
│
├── schemas/
│   ├── user.py
│   └── application.py
│
├── services/
│   └── auth_service.py
│
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ravikumar0444/JobApplicationTracker.git
```

### 2. Navigate to the Project Directory

```bash
cd JobApplicationTracker
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

Add your PostgreSQL database connection string:

```env
SQLALCHEMY_DATABASE_URL=postgresql://username:password@localhost:5432/job_tracker
```

Replace the credentials with your PostgreSQL configuration.

### 6. Run the Application

```bash
uvicorn main:app --reload
```

The backend server will start at:

```text
http://127.0.0.1:8000
```

## 📡 API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and generate JWT token |

### Job Applications

| Method | Endpoint | Description |
|---|---|---|
| POST | `/applications/application` | Create a job application |
| GET | `/applications/` | Get all user applications |
| GET | `/applications/application` | Search, filter and sort applications |
| GET | `/applications/application/{id}` | Get application by ID |
| PUT | `/applications/application/{id}` | Update an application |
| DELETE | `/applications/application/{id}` | Delete an application |
| GET | `/applications/status/{status}` | Filter applications by status |
| GET | `/applications/my-profile` | Get authenticated user profile |

**Note:** Application endpoints require JWT authentication using the Bearer token.

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

After starting the server, visit:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can use Swagger UI to test authentication and application management endpoints.

## 🔐 Security

- Passwords are hashed before being stored in the database.
- JWT tokens are used for authentication.
- Protected routes require valid authentication.
- Application records are associated with individual users.
- Users cannot access or modify another user's applications through the API.

## 🎯 Project Objective

The main objective of CareerTrack is to simplify the job application process by providing a centralized platform where job seekers can maintain their application records, monitor recruitment progress, and organize their job search activities efficiently.

## 👨‍💻 Author

**Ravi Ranjan Kumar Ray**

- GitHub: [@Ravikumar0444](https://github.com/Ravikumar0444)

---

⭐ If you find this project useful, consider giving it a star!