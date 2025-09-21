from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import re
from datetime import datetime
import logging
from chatbot_engine import KonguChatbotEngine

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Kongu chatbot engine
chatbot = KonguChatbotEngine()

@app.route('/')
def index():
    """Render the Kongu Engineering College chatbot interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages from students and prospective students"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'error': 'Please enter your question about Kongu Engineering College',
                'status': 'error'
            }), 400
        
        # Get response from Kongu chatbot engine
        bot_response = chatbot.get_response(user_message)
        
        # Log the conversation for Kongu college analytics
        logger.info(f"Kongu Student Query: {user_message}")
        logger.info(f"Kongu Assistant Response: {bot_response}")
        
        return jsonify({
            'response': bot_response,
            'timestamp': datetime.now().isoformat(),
            'status': 'success',
            'college': 'Kongu Engineering College, Erode'
        })
    
    except Exception as e:
        logger.error(f"Error in Kongu chatbot: {str(e)}")
        return jsonify({
            'error': 'Sorry, I encountered an issue. Please contact Kongu Engineering College directly at +91-4294-226602',
            'status': 'error'
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint for Kongu chatbot system"""
    return jsonify({
        'status': 'healthy',
        'college': 'Kongu Engineering College',
        'location': 'Perundurai, Erode - 638060',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/topics')
def get_topics():
    """Get available topics specific to Kongu Engineering College"""
    topics = chatbot.get_kongu_topics()
    return jsonify({
        'topics': topics,
        'college': 'Kongu Engineering College, Erode',
        'status': 'success'
    })

@app.route('/api/contact')
def get_contact_info():
    """Get Kongu Engineering College contact information"""
    contact_info = chatbot.get_contact_details()
    return jsonify({
        'contact': contact_info,
        'status': 'success'
    })

@app.route('/api/programs')
def get_programs():
    """Get list of B.E/B.Tech programs at Kongu Engineering College"""
    programs = chatbot.get_engineering_programs()
    return jsonify({
        'programs': programs,
        'college': 'Kongu Engineering College',
        'status': 'success'
    })

if __name__ == '__main__':
    print("🎓 Starting Kongu Engineering College Chatbot...")
    print("📍 Location: Perundurai, Erode - 638060, Tamil Nadu")
    print("🌐 Access: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)