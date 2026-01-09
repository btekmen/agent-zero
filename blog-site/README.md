# Modern Blog Site

A beautiful, fully-functional blog site built from scratch with Flask, SQLAlchemy, and modern web technologies.

![Blog Site](https://img.shields.io/badge/Flask-3.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

- **Modern, Responsive Design** - Beautiful UI that works on all devices
- **Admin Dashboard** - Easy-to-use interface for managing blog posts
- **Rich Content Support** - Write blog posts with formatted text
- **Tag System** - Organize posts with tags for better categorization
- **Draft/Publish System** - Save drafts and publish when ready
- **RESTful API** - JSON endpoints for programmatic access
- **SQLite Database** - Lightweight, file-based database (no setup required)
- **Search & Filter** - Find posts easily (coming soon)
- **Dark Mode Support** - Automatic dark mode based on system preferences

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Navigate to the blog-site directory:
```bash
cd blog-site
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

5. Open your browser and visit:
```
http://localhost:5000
```

That's it! The database will be automatically created with sample posts on first run.

## Usage

### For Readers

- **Homepage** (`/`) - View all published blog posts
- **Post View** (`/post/<id>`) - Read individual blog posts
- **API Access** (`/api/posts`) - Get posts as JSON

### For Administrators

- **Admin Dashboard** (`/admin`) - Manage all posts
- **Create Post** (`/admin/new`) - Write new blog posts
- **Edit Post** (`/admin/edit/<id>`) - Update existing posts
- **Delete Post** - Remove posts from the dashboard

### Creating a Blog Post

1. Go to `/admin`
2. Click "New Post"
3. Fill in the form:
   - **Title**: Eye-catching post title
   - **Author**: Your name
   - **Content**: Your post content (supports line breaks)
   - **Tags**: Comma-separated tags (e.g., "tech, tutorial, python")
   - **Published**: Check to make the post visible on the homepage
4. Click "Create Post"

### Editing Posts

1. Go to `/admin`
2. Click the edit icon (✏️) next to any post
3. Make your changes
4. Click "Update Post"

### Managing Posts

From the admin dashboard, you can:
- **View** posts by clicking the eye icon (👁️)
- **Edit** posts by clicking the edit icon (✏️)
- **Delete** posts by clicking the delete icon (🗑️)
- See post status (Published/Draft)
- View creation dates

## Project Structure

```
blog-site/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── instance/              # SQLite database (auto-created)
│   └── blog.db
├── static/                # Static assets
│   ├── css/
│   │   └── style.css      # Main stylesheet
│   ├── js/
│   │   └── main.js        # JavaScript functionality
│   └── images/            # Image assets
└── templates/             # HTML templates
    ├── base.html          # Base template
    ├── index.html         # Homepage
    ├── post.html          # Single post view
    ├── admin.html         # Admin dashboard
    └── edit_post.html     # Post editor
```

## API Endpoints

### GET /api/posts
Get all published posts as JSON.

**Response:**
```json
[
  {
    "id": 1,
    "title": "Post Title",
    "content": "Post content...",
    "author": "Author Name",
    "created_at": "2026-01-09 12:00",
    "updated_at": "2026-01-09 12:00",
    "published": true,
    "tags": ["tag1", "tag2"]
  }
]
```

### GET /api/post/<id>
Get a single post by ID.

**Response:**
```json
{
  "id": 1,
  "title": "Post Title",
  "content": "Post content...",
  "author": "Author Name",
  "created_at": "2026-01-09 12:00",
  "updated_at": "2026-01-09 12:00",
  "published": true,
  "tags": ["tag1", "tag2"]
}
```

## Customization

### Change the Site Title

Edit `templates/base.html` and update the nav-brand section:
```html
<div class="nav-brand">
    <a href="{{ url_for('index') }}">Your Blog Name</a>
</div>
```

### Customize Colors

Edit `static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary-color: #6366f1;  /* Change primary color */
    --secondary-color: #8b5cf6; /* Change secondary color */
    /* ... more variables */
}
```

### Add Custom JavaScript

Add your custom code to `static/js/main.js` or create new JS files and include them in the templates.

### Change Database Location

Edit `app.py` and modify the database URI:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///your_path/blog.db'
```

## Security Notes

**IMPORTANT**: Before deploying to production:

1. Change the secret key in `app.py`:
```python
app.config['SECRET_KEY'] = 'your-unique-secret-key-here'
```

2. Add authentication for the admin panel
3. Use environment variables for sensitive configuration
4. Enable HTTPS
5. Set `debug=False` in production

## Deployment

### Using Gunicorn (Production)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Run with Gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker

Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t blog-site .
docker run -p 5000:5000 blog-site
```

## Troubleshooting

### Database Issues

If you encounter database errors, delete the database and restart:
```bash
rm instance/blog.db
python app.py
```

### Port Already in Use

Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Change 5000 to 8000
```

### Template Not Found

Make sure you're running the app from the blog-site directory:
```bash
cd blog-site
python app.py
```

## Future Enhancements

- [ ] User authentication and authorization
- [ ] Comment system
- [ ] Image upload functionality
- [ ] Full-text search
- [ ] RSS feed
- [ ] Social media sharing
- [ ] Markdown editor
- [ ] Post categories
- [ ] Analytics dashboard
- [ ] Email notifications

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
- Check the troubleshooting section above
- Review the code comments in `app.py`
- Examine the browser console for JavaScript errors

## Credits

Built with:
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - Database ORM
- [SQLite](https://www.sqlite.org/) - Database
- Modern CSS and JavaScript

---

Made with ❤️ for the blogging community
