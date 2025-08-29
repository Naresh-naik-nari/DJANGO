# School Management System

A Django REST API backend with React frontend for managing students, teachers, and administrators.

## Features

- **Custom User Model** with roles (admin, teacher, student)
- **JWT Authentication** for secure API access
- **Role-based Permissions** using Django REST Framework
- **CRUD APIs** for Users, Students, and Teachers
- **Hybrid Database**: SQLite for Django models, MongoDB for Student/Teacher data
- **React Frontend** with modern UI components
- **Responsive Design** with CSS styling

## Tech Stack

### Backend
- Django 5.1.1
- Django REST Framework
- JWT Authentication (djangorestframework-simplejwt)
- MongoDB (mongoengine)
- SQLite (for Django core models)

### Frontend
- React 18
- React Router DOM
- Vite (build tool)
- CSS for styling

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB (running on localhost:27017)

### Backend Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Django migrations:**
   ```bash
   python manage.py migrate
   ```

3. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

4. **Start Django server:**
   ```bash
   python manage.py runserver
   ```
   Backend will be available at: http://localhost:8000

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Start React development server:**
   ```bash
   npm run dev
   ```
   Frontend will be available at: http://localhost:5173

## API Endpoints

### Authentication
- `POST /api/auth/login/` - Login
- `POST /api/auth/register/` - Register
- `POST /api/auth/refresh/` - Refresh JWT token

### User Management (Admin only)
- `GET /api/users/` - List all users
- `GET /api/users/<id>/` - Get user details
- `PUT /api/users/<id>/` - Update user
- `DELETE /api/users/<id>/` - Delete user

### Student Management (Admin/Teacher)
- `GET /api/students/` - List students
- `POST /api/students/` - Create student
- `GET /api/students/<id>/` - Get student details
- `PUT /api/students/<id>/` - Update student
- `DELETE /api/students/<id>/` - Delete student

### Teacher Management (Admin only)
- `GET /api/teachers/` - List teachers
- `POST /api/teachers/` - Create teacher
- `GET /api/teachers/<id>/` - Get teacher details
- `PUT /api/teachers/<id>/` - Update teacher
- `DELETE /api/teachers/<id>/` - Delete teacher

### Profile & Dashboard
- `GET /api/profile/` - Get user profile
- `PUT /api/profile/update/` - Update profile
- `GET /api/dashboard/` - Role-specific dashboard

## User Roles

### Admin
- Full access to all features
- Can manage users, students, and teachers
- Access to admin dashboard

### Teacher
- Can view and manage students
- Access to teacher dashboard
- Limited user management

### Student
- Can view own profile
- Access to student dashboard
- No management permissions

## Database Architecture

### SQLite (Django ORM)
- `CustomUser` - User authentication and basic info
- `Post` - Blog posts (legacy)
- `postDetailes` - Post details (legacy)

### MongoDB (MongoEngine)
- `Student` - Student-specific data
- `Teacher` - Teacher-specific data

## Frontend Components

- **Login/Register** - Authentication forms
- **Dashboard** - Role-specific overview
- **Profile** - User profile management
- **User Management** - Admin user management
- **Student Management** - Student CRUD operations
- **Teacher Management** - Teacher CRUD operations
- **Navbar** - Navigation with role-based links

## Security Features

- JWT token-based authentication
- Role-based access control
- Password validation
- CORS configuration for frontend
- Protected routes in React

## Running the Project

1. **Start MongoDB** (if not already running)
2. **Start Django backend:**
   ```bash
   python manage.py runserver
   ```
3. **Start React frontend:**
   ```bash
   cd frontend
   npm run dev
   ```
4. **Access the application:**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - Django Admin: http://localhost:8000/admin

## Default Credentials

After creating a superuser, you can log in with:
- Email: (your superuser email)
- Password: (your superuser password)

## Troubleshooting

- **MongoDB Connection**: Ensure MongoDB is running on localhost:27017
- **Migration Issues**: Delete `db.sqlite3` and `application/migrations/*.py` (except `__init__.py`) and run `python manage.py makemigrations` and `python manage.py migrate`
- **Frontend Issues**: Run `npm install` in the frontend directory
- **Port Conflicts**: Change ports in `manage.py runserver 8001` or `npm run dev -- --port 3000` 