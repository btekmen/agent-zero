"""
Flask Blog Application
A simple, elegant blog site with admin functionality
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    published = db.Column(db.Boolean, default=True)
    tags = db.Column(db.String(200))

    def __repr__(self):
        return f'<Post {self.title}>'

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'author': self.author,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M'),
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M'),
            'published': self.published,
            'tags': self.tags.split(',') if self.tags else []
        }

# Routes
@app.route('/')
def index():
    """Display all published blog posts"""
    posts = Post.query.filter_by(published=True).order_by(Post.created_at.desc()).all()
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def view_post(post_id):
    """View a single blog post"""
    post = Post.query.get_or_404(post_id)
    if not post.published:
        flash('This post is not published yet.', 'warning')
        return redirect(url_for('index'))
    return render_template('post.html', post=post)

@app.route('/admin')
def admin():
    """Admin dashboard to manage posts"""
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('admin.html', posts=posts)

@app.route('/admin/new', methods=['GET', 'POST'])
def new_post():
    """Create a new blog post"""
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        author = request.form.get('author')
        tags = request.form.get('tags')
        published = request.form.get('published') == 'on'

        post = Post(
            title=title,
            content=content,
            author=author,
            tags=tags,
            published=published
        )

        db.session.add(post)
        db.session.commit()

        flash('Post created successfully!', 'success')
        return redirect(url_for('admin'))

    return render_template('edit_post.html', post=None)

@app.route('/admin/edit/<int:post_id>', methods=['GET', 'POST'])
def edit_post(post_id):
    """Edit an existing blog post"""
    post = Post.query.get_or_404(post_id)

    if request.method == 'POST':
        post.title = request.form.get('title')
        post.content = request.form.get('content')
        post.author = request.form.get('author')
        post.tags = request.form.get('tags')
        post.published = request.form.get('published') == 'on'
        post.updated_at = datetime.utcnow()

        db.session.commit()

        flash('Post updated successfully!', 'success')
        return redirect(url_for('admin'))

    return render_template('edit_post.html', post=post)

@app.route('/admin/delete/<int:post_id>', methods=['POST'])
def delete_post(post_id):
    """Delete a blog post"""
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()

    flash('Post deleted successfully!', 'success')
    return redirect(url_for('admin'))

@app.route('/api/posts')
def api_posts():
    """API endpoint to get all posts as JSON"""
    posts = Post.query.filter_by(published=True).order_by(Post.created_at.desc()).all()
    return jsonify([post.to_dict() for post in posts])

@app.route('/api/post/<int:post_id>')
def api_post(post_id):
    """API endpoint to get a single post as JSON"""
    post = Post.query.get_or_404(post_id)
    return jsonify(post.to_dict())

# Initialize database
def init_db():
    """Initialize the database with sample data"""
    with app.app_context():
        db.create_all()

        # Check if we already have posts
        if Post.query.count() == 0:
            # Create sample posts
            sample_posts = [
                Post(
                    title='Welcome to My Blog',
                    content='''# Welcome!

This is your first blog post. You can edit or delete this post from the admin panel.

## Features

- **Markdown-style** formatting support
- Easy-to-use admin interface
- Responsive design
- Tag support
- Publish/unpublish posts

## Getting Started

Visit `/admin` to create, edit, or delete posts. Happy blogging!''',
                    author='Admin',
                    tags='welcome,introduction'
                ),
                Post(
                    title='How to Use This Blog',
                    content='''# Blog Usage Guide

This blog system is simple yet powerful. Here's what you can do:

## For Readers

- Browse posts on the homepage
- Click on any post to read the full content
- Filter posts by tags (coming soon!)

## For Administrators

1. Go to `/admin` to access the admin panel
2. Create new posts with the "New Post" button
3. Edit existing posts by clicking the edit icon
4. Delete posts you no longer need
5. Toggle the published status to control visibility

## Content Tips

- Use clear, descriptive titles
- Break content into sections with headings
- Add relevant tags for better organization
- Preview before publishing

Enjoy your blogging experience!''',
                    author='Admin',
                    tags='tutorial,guide'
                ),
                Post(
                    title='About This Blog Platform',
                    content='''# About

This blog platform is built with:

- **Flask**: A lightweight Python web framework
- **SQLAlchemy**: For database management
- **SQLite**: Simple, file-based database
- **HTML/CSS/JavaScript**: Modern, responsive frontend

## Design Philosophy

Simple, clean, and functional. No unnecessary complexity.

## Future Enhancements

- User authentication
- Comment system
- Image uploads
- Search functionality
- RSS feed

Stay tuned for updates!''',
                    author='Admin',
                    tags='about,technical'
                )
            ]

            for post in sample_posts:
                db.session.add(post)

            db.session.commit()
            print('Database initialized with sample posts!')

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
