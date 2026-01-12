# Portfolio Website - Kalyan Shrestha

A professional, corporate-level portfolio website showcasing software development skills, projects, and experience. Built with Python Flask backend and modern vanilla JavaScript frontend.

![Portfolio Preview](https://img.shields.io/badge/Status-Production_Ready-success)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-lightgrey)

## 🌟 Features

- **Modern Design**: Premium aesthetics with glassmorphism effects and smooth animations
- **Fully Responsive**: Optimized for all devices (desktop, tablet, mobile)
- **Contact Form**: Functional contact form with database storage
- **Smooth Animations**: Intersection observer-based scroll animations
- **Professional Sections**: Hero, About, Skills, Projects, Education, Contact
- **Clean Code**: Well-documented, maintainable codebase
- **RESTful API**: Flask backend with proper error handling

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **Flask 3.0** - Web framework
- **SQLAlchemy** - ORM for database operations
- **Flask-CORS** - Cross-origin resource sharing
- **SQLite** - Database (easily upgradeable to PostgreSQL)

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Custom properties, animations, gradients
- **JavaScript (ES6+)** - Vanilla JS, no frameworks
- **Font Awesome 6** - Icons
- **Google Fonts (Inter)** - Typography

## 📁 Project Structure

```
d:/Ecommerce/
├── app.py                    # Main Flask application
├── models.py                 # Database models
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── portfolio.db              # SQLite database (auto-generated)
├── static/
│   ├── index.html           # Main HTML file
│   ├── css/
│   │   └── style.css        # Stylesheet
│   ├── js/
│   │   └── main.js          # JavaScript functionality
│   └── assets/              # Images and media
├── .gitignore
└── README.md
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download
```bash
cd d:/Ecommerce
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Access the Website
Open your browser and navigate to:
```
http://localhost:5000
```

## 📧 Contact Form Setup

The contact form automatically stores submissions in a SQLite database. To view submissions:

1. The database file `portfolio.db` is created automatically on first run
2. Access messages programmatically via the `/api/messages` endpoint
3. Or use a SQLite browser tool to view the database directly

### API Endpoints

- `GET /` - Serve portfolio website
- `POST /api/contact` - Submit contact form
  ```json
  {
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Project Inquiry",
    "message": "Hello, I'd like to discuss..."
  }
  ```
- `GET /api/messages` - Retrieve all messages (for reference)

## 🎨 Customization

### Update Personal Information
Edit `static/index.html`:
- Line 45-80: Hero section (name, title, tagline)
- Line 90-150: About section
- Line 160-250: Skills section
- Line 260-400: Projects section
- Line 410-450: Education section
- Line 460-550: Contact information

### Change Color Scheme
Edit `static/css/style.css` (lines 9-20):
```css
:root {
    --primary-color: #6366f1;      /* Main brand color */
    --secondary-color: #8b5cf6;    /* Secondary color */
    --accent-color: #ec4899;       /* Accent color */
}
```

### Add Projects
Edit the projects section in `static/index.html` (lines 260-400) to add your own projects.

## 🔒 Security & Production

### Before Deployment:

1. **Change Secret Key** in `config.py`:
   ```python
   SECRET_KEY = 'your-secure-random-key-here'
   ```

2. **Use Production Database**:
   ```python
   SQLALCHEMY_DATABASE_URI = 'postgresql://user:pass@localhost/dbname'
   ```

3. **Disable Debug Mode** in `app.py`:
   ```python
   app.run(debug=False)
   ```

4. **Use Production Server** (Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

## 📱 Responsive Breakpoints

- **Desktop**: > 768px
- **Tablet**: 481px - 768px
- **Mobile**: < 480px

## 🎯 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## 📄 License

This project is open source and available for personal and commercial use.

## 👨‍💻 Developer

**Kalyan Shrestha**
- Email: sthakalyan@gmail.com
- Phone: +977 9813088845 / +977 9745352058
- Student at Advanced College of Engineering and Management

## 🤝 Contributing

Feel free to fork this project and customize it for your own portfolio!

## 📝 Notes

- Database is automatically created on first run
- Contact form submissions are stored in SQLite database
- All animations are CSS-based for optimal performance
- Vanilla JavaScript - no external dependencies required

## 🐛 Troubleshooting

### Database Error
If you encounter database errors, delete `portfolio.db` and restart the application.

### Port Already in Use
Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```

### Static Files Not Loading
Ensure the `static` folder structure is correct and all files are in their proper locations.

---

**Built with ❤️ by Kalyan Shrestha**
