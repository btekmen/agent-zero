// Main JavaScript for Blog Site

// Auto-hide alerts after 5 seconds
document.addEventListener('DOMContentLoaded', () => {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Add character counter to content textarea
    const contentTextarea = document.querySelector('#content');
    if (contentTextarea) {
        const counter = document.createElement('small');
        counter.className = 'form-help';
        counter.style.textAlign = 'right';
        counter.style.marginTop = '0.5rem';

        const updateCounter = () => {
            const length = contentTextarea.value.length;
            counter.textContent = `${length} characters`;
        };

        contentTextarea.addEventListener('input', updateCounter);
        contentTextarea.parentElement.appendChild(counter);
        updateCounter();
    }

    // Form validation
    const forms = document.querySelectorAll('.post-form');
    forms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const title = form.querySelector('#title');
            const content = form.querySelector('#content');

            if (title && title.value.trim().length < 3) {
                e.preventDefault();
                alert('Title must be at least 3 characters long');
                title.focus();
                return;
            }

            if (content && content.value.trim().length < 10) {
                e.preventDefault();
                alert('Content must be at least 10 characters long');
                content.focus();
                return;
            }
        });
    });

    // Add loading animation to buttons on form submit
    forms.forEach(form => {
        form.addEventListener('submit', () => {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span style="opacity: 0.7;">Saving...</span>';
            }
        });
    });

    // Keyboard shortcuts
    document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + K to focus search (if implemented)
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            console.log('Search shortcut pressed');
        }

        // Escape key to close modals or cancel forms
        if (e.key === 'Escape') {
            const alerts = document.querySelectorAll('.alert');
            alerts.forEach(alert => alert.remove());
        }
    });

    // Add visual feedback for delete actions
    const deleteForms = document.querySelectorAll('form[onsubmit*="delete"]');
    deleteForms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const row = form.closest('tr');
            if (row) {
                row.style.opacity = '0.5';
            }
        });
    });

    // Add tooltips for icon buttons
    const iconButtons = document.querySelectorAll('.btn-icon');
    iconButtons.forEach(btn => {
        btn.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.2)';
        });
        btn.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });

    // Format dates in a more readable way
    const formatDates = () => {
        const dates = document.querySelectorAll('.date');
        dates.forEach(dateElement => {
            const dateStr = dateElement.textContent.trim();
            try {
                const date = new Date(dateStr);
                const now = new Date();
                const diffTime = Math.abs(now - date);
                const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

                if (diffDays === 0) {
                    dateElement.textContent = 'Today';
                } else if (diffDays === 1) {
                    dateElement.textContent = 'Yesterday';
                } else if (diffDays < 7) {
                    dateElement.textContent = `${diffDays} days ago`;
                }
            } catch (e) {
                // Keep original date if parsing fails
            }
        });
    };

    // Run date formatting
    formatDates();

    // Add animation to post cards on scroll
    const observeElements = () => {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }
            });
        }, { threshold: 0.1 });

        const cards = document.querySelectorAll('.post-card');
        cards.forEach((card, index) => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(20px)';
            card.style.transition = `all 0.5s ease ${index * 0.1}s`;
            observer.observe(card);
        });
    };

    observeElements();

    // Console Easter egg
    console.log('%c🎨 Welcome to the Blog Site!', 'font-size: 20px; color: #6366f1; font-weight: bold;');
    console.log('%cBuilt with Flask, HTML, CSS, and JavaScript', 'font-size: 14px; color: #8b5cf6;');
});

// API Helper Functions
const BlogAPI = {
    async getPosts() {
        try {
            const response = await fetch('/api/posts');
            return await response.json();
        } catch (error) {
            console.error('Error fetching posts:', error);
            return [];
        }
    },

    async getPost(postId) {
        try {
            const response = await fetch(`/api/post/${postId}`);
            return await response.json();
        } catch (error) {
            console.error('Error fetching post:', error);
            return null;
        }
    }
};

// Make API available globally
window.BlogAPI = BlogAPI;
