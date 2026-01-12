"""
Flask Application for Kalyan Shrestha's Portfolio Website
A professional portfolio with contact form and modern design
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from config import Config
from models import db, ContactMessage
import os

# Initialize Flask app
app = Flask(__name__, static_folder='static')
app.config.from_object(Config)

# Initialize extensions
CORS(app)
db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()


@app.route('/')
def index():
    """Serve the main portfolio page"""
    return send_from_directory('static', 'index.html')


@app.route('/api/contact', methods=['POST'])
def contact():
    """
    Handle contact form submissions
    Expects JSON: {name, email, subject, message}
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'subject', 'message']
        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400
        
        # Create new contact message
        new_message = ContactMessage(
            name=data['name'],
            email=data['email'],
            subject=data['subject'],
            message=data['message']
        )
        
        # Save to database
        db.session.add(new_message)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Thank you for your message! I will get back to you soon.'
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error': 'An error occurred while processing your request.'
        }), 500


@app.route('/api/messages', methods=['GET'])
def get_messages():
    """Get all contact messages (for reference)"""
    try:
        messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
        return jsonify({
            'success': True,
            'messages': [msg.to_dict() for msg in messages]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({'error': 'Resource not found'}), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Run the application
    print("Starting Kalyan Shrestha's Portfolio Website...")
    print("Visit: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
