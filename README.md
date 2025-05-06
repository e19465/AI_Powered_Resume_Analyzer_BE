# AI-Powered Resume Analyzer

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Django](https://img.shields.io/badge/django-4.2%2B-green)
![DRF](https://img.shields.io/badge/DRF-3.14%2B-red)

A powerful backend application that leverages AI to analyze resumes, find the best matches, and provide intelligent insights for recruitment processes.

## 🌟 Features

### Resume Analysis

- **Single/Multiple Resume Analysis**: Upload and analyze one or multiple resumes simultaneously
- **Best Match Detection**: Automatically identify the best matching candidates from a pool of resumes
- **Result Storage**: Securely store analysis results for future reference
- **AI-Powered Insights**: Get detailed analysis and recommendations for each resume

### Technical Features

- **Modern Authentication**:

  - Custom JWT-based authentication with secure cookie handling
  - Social authentication integration with Google
  - Secure session management

- **API Documentation**:

  - Interactive Swagger UI interface
  - Comprehensive API documentation
  - Enhanced UI for better developer experience

- **File Management**:

  - Cloudinary integration for secure file uploads
  - Efficient file storage and retrieval
  - Support for multiple file formats

- **Communication**:
  - AWS SES email service integration
  - Newsletter subscription service
  - Automated email notifications

## 🛠️ Technology Stack

- **Backend Framework**: Django with Django Rest Framework
- **Authentication**: Djoser with custom JWT implementation
- **Documentation**: Swagger UI (drf-spectacular)
- **File Storage**: Cloudinary
- **Email Service**: AWS SES
- **Social Auth**: Google OAuth2

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Django 4.2+
- Virtual environment (recommended)

### Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/resume-analyzer.git
cd resume-analyzer
```

2. Create and activate virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:

```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

## 📚 API Documentation

Access the API documentation at:

```
http://localhost:8000/api/schema/swagger-ui/
```

## 🔒 Security Features

- Secure cookie-based JWT authentication
- CSRF protection
- CORS configuration
- Rate limiting
- Secure file upload handling
- Environment variable management

## 📧 Newsletter Service

The application includes a newsletter service that:

- Manages subscriber lists
- Handles subscription/unsubscription
- Sends periodic updates
- Tracks engagement metrics

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links

- [Repository](https://github.com/yourusername/resume-analyzer)
- [API Documentation](http://localhost:8000/api/schema/swagger-ui/)
- [Issue Tracker](https://github.com/yourusername/resume-analyzer/issues)

## 📞 Support

For support, please open an issue in the GitHub repository or contact the maintainers.

---

Made with ❤️ by [Your Name]
