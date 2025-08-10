# Django-React Notes Application

A full-stack web application built with Django (backend) and React (frontend) that allows users to create, manage, and organize personal notes with user authentication and a modern responsive interface.

## 🚀 Features

- **User Authentication**: Secure JWT-based authentication system
- **Notes Management**: Create, read, update, and delete personal notes
- **Product Management**: E-commerce product catalog with categories
- **Responsive Design**: Modern UI built with React and CSS
- **Protected Routes**: Secure access to authenticated user content
- **RESTful API**: Clean Django REST Framework backend
- **Real-time Updates**: Dynamic content updates without page refresh

## 🏗️ Project Structure

```
django-react-app-noes/
├── frontend/                 # React frontend application
│   ├── src/
│   │   ├── components/      # Reusable React components
│   │   ├── pages/          # Page components (Home, Login, Register)
│   │   ├── api.js          # API communication functions
│   │   ├── constant.js     # Application constants
│   │   └── App.jsx         # Main application component
│   ├── package.json        # Frontend dependencies
│   └── vite.config.js      # Vite build configuration
├── myapp/                   # Django application
│   ├── models.py           # Database models (Note, Product)
│   ├── views.py            # API views and business logic
│   ├── serializers.py      # Data serialization
│   └── urls.py             # URL routing
├── myproject/              # Django project settings
│   ├── settings.py         # Project configuration
│   ├── urls.py             # Main URL routing
│   └── wsgi.py             # WSGI application entry point
├── manage.py               # Django management script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🛠️ Technology Stack

### Backend
- **Django 5.2.5**: Web framework for rapid development
- **Django REST Framework**: Powerful toolkit for building Web APIs
- **JWT Authentication**: Secure token-based authentication
- **PostgreSQL**: Database (with SQLite for development)
- **CORS Headers**: Cross-origin resource sharing support

### Frontend
- **React 19.1.1**: Modern JavaScript library for building user interfaces
- **React Router DOM**: Client-side routing
- **Vite**: Fast build tool and development server
- **Axios**: HTTP client for API communication
- **JWT Decode**: JWT token parsing

## 📋 Prerequisites

Before running this application, make sure you have the following installed:

- **Python 3.8+** (with pip)
- **Node.js 18+** (with npm)
- **PostgreSQL** (optional, SQLite is used by default)
- **Git** (for version control)

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd django-react-app-noes
```

### 2. Backend Setup (Django)

#### Create and Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Install Python Dependencies

```bash
pip install -r requirements.txt
```

#### Environment Configuration

Create a `.env` file in the root directory:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (optional - for PostgreSQL)
DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# JWT Settings
JWT_ACCESS_TOKEN_LIFETIME=30
JWT_REFRESH_TOKEN_LIFETIME=1440
```

#### Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

#### Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

#### Start Django Development Server

```bash
python manage.py runserver
```

The Django backend will be available at `http://127.0.0.1:8000/`

### 3. Frontend Setup (React)

#### Navigate to Frontend Directory

```bash
cd frontend
```

#### Install Node.js Dependencies

```bash
npm install
```

#### Start Development Server

```bash
npm run dev
```

The React frontend will be available at `http://localhost:5173/`

## 🔧 Configuration

### Django Settings

Key configuration options in `myproject/settings.py`:

- **DEBUG**: Set to `False` in production
- **ALLOWED_HOSTS**: Configure allowed domains
- **CORS_ORIGIN_ALLOW_ALL**: Set to `False` in production and specify allowed origins
- **JWT Token Lifetimes**: Configure token expiration times

### Frontend Configuration

API endpoints are configured in `frontend/src/api.js`. Update the base URL if your Django server runs on a different port.

## 📱 Usage

### 1. User Registration & Login

1. Navigate to `/register` to create a new account
2. Use `/login` to authenticate with existing credentials
3. JWT tokens are automatically stored in localStorage

### 2. Managing Notes

- **Create Note**: Use the form on the home page
- **View Notes**: All your notes are displayed on the home page
- **Edit Note**: Click on a note to modify its content
- **Delete Note**: Remove unwanted notes

### 3. Product Management

- **Add Products**: Create new products with categories
- **View Catalog**: Browse all available products
- **Manage Inventory**: Update stock levels and product details

### 4. API Endpoints

#### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/refresh/` - Refresh JWT token

#### Notes
- `GET /api/notes/` - List user's notes
- `POST /api/notes/` - Create new note
- `GET /api/notes/{id}/` - Retrieve specific note
- `PUT /api/notes/{id}/` - Update note
- `DELETE /api/notes/{id}/` - Delete note

#### Products
- `GET /api/products/` - List all products
- `POST /api/products/` - Create new product
- `GET /api/products/{id}/` - Retrieve specific product
- `PUT /api/products/{id}/` - Update product
- `DELETE /api/products/{id}/` - Delete product

## 🧪 Testing

### Backend Testing

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test myapp
```

### Frontend Testing

```bash
cd frontend
npm run lint
```

## 🚀 Deployment

### Production Checklist

1. **Django Settings**
   - Set `DEBUG = False`
   - Configure `ALLOWED_HOSTS`
   - Use environment variables for sensitive data
   - Set up proper database (PostgreSQL recommended)

2. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

3. **Frontend Build**
   ```bash
   cd frontend
   npm run build
   ```

4. **Web Server**
   - Use Gunicorn or uWSGI for Django
   - Configure Nginx as reverse proxy
   - Set up SSL certificates

### Environment Variables

Ensure these are set in production:

```env
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@host:port/dbname
CORS_ORIGIN_WHITELIST=https://yourdomain.com
```

## 🔒 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Protected Routes**: Client-side route protection
- **CORS Configuration**: Controlled cross-origin access
- **User Isolation**: Users can only access their own data
- **Input Validation**: Server-side data validation

## 🐛 Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure Django CORS settings are configured correctly
2. **JWT Token Expired**: Check token lifetime settings
3. **Database Connection**: Verify database configuration
4. **Port Conflicts**: Ensure Django (8000) and React (5173) ports are available

### Debug Mode

Enable Django debug mode for detailed error messages:

```python
DEBUG = True
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review Django and React documentation
3. Create an issue in the repository
4. Contact the development team

## 🔄 Updates & Maintenance

- **Regular Updates**: Keep dependencies updated
- **Security Patches**: Monitor for security vulnerabilities
- **Performance Monitoring**: Monitor application performance
- **Backup Strategy**: Implement regular database backups

---

**Happy Coding! 🎉**

This application demonstrates modern full-stack development practices with Django and React, providing a solid foundation for building scalable web applications.
