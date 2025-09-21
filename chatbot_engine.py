import json
import re
from difflib import get_close_matches
from typing import List, Dict, Any
import random

class CollegeChatbotEngine:
    """
    Core chatbot engine that handles natural language processing
    and response generation for college-related queries
    """
    
    def __init__(self):
        self.knowledge_base = self._load_knowledge_base()
        self.conversation_history = []
        self.greeting_patterns = [
            r'\b(hi|hello|hey|greetings|good morning|good afternoon|good evening)\b',
            r'\b(what\'s up|how are you|howdy)\b'
        ]
        self.farewell_patterns = [
            r'\b(bye|goodbye|see you|farewell|thanks|thank you)\b',
            r'\b(that\'s all|no more questions|i\'m done)\b'
        ]
    
    def _load_knowledge_base(self) -> Dict[str, Any]:
        """Load the knowledge base from JSON file"""
        try:
            with open('knowledge_base.json', 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            # Return default knowledge base if file not found
            return self._get_default_knowledge_base()
    
    def _get_default_knowledge_base(self) -> Dict[str, Any]:
        """Return a default knowledge base"""
        return {
            "admissions": {
                "requirements": "General admission requirements include high school diploma, entrance exam scores, and application form.",
                "deadline": "Admission applications are typically due by March 31st for the fall semester.",
                "process": "The admission process involves online application, document submission, and entrance exam.",
                "contact": "For admissions inquiries, contact admissions@college.edu or call (555) 123-4567."
            },
            "courses": {
                "undergraduate": "We offer undergraduate programs in Engineering, Business, Arts, Sciences, and Medicine.",
                "graduate": "Graduate programs include Master's and PhD degrees in various specializations.",
                "duration": "Undergraduate programs are typically 4 years, while Master's programs are 2 years.",
                "credits": "Most undergraduate programs require 120-140 credit hours for graduation."
            },
            "fees": {
                "tuition": "Annual tuition fees range from $15,000 to $35,000 depending on the program.",
                "accommodation": "Campus housing costs approximately $8,000-12,000 per academic year.",
                "scholarships": "Merit-based and need-based scholarships are available for eligible students.",
                "payment": "Fees can be paid online, by check, or through installment plans."
            },
            "campus": {
                "facilities": "Campus includes library, labs, sports complex, cafeteria, and student centers.",
                "location": "Our main campus is located in the heart of the city with easy transportation access.",
                "housing": "On-campus dormitories and apartments are available for students.",
                "activities": "Various clubs, sports teams, and cultural activities are available."
            },
            "general": {
                "about": "We are a prestigious institution committed to academic excellence and student success.",
                "contact": "Main office: (555) 123-4567, Email: info@college.edu",
                "hours": "Office hours: Monday-Friday 8:00 AM - 5:00 PM"
            }
        }
    
    def get_response(self, user_message: str) -> str:
        """Generate response based on user message"""
        user_message = user_message.lower().strip()
        
        # Add to conversation history
        self.conversation_history.append(user_message)
        
        # Check for greetings
        if self._is_greeting(user_message):
            return self._get_greeting_response()
        
        # Check for farewells
        if self._is_farewell(user_message):
            return self._get_farewell_response()
        
        # Find best matching response
        response = self._find_best_response(user_message)
        
        if response:
            return response
        else:
            return self._get_default_response()
    
    def _is_greeting(self, message: str) -> bool:
        """Check if message is a greeting"""
        for pattern in self.greeting_patterns:
            if re.search(pattern, message, re.IGNORECASE):
                return True
        return False
    
    def _is_farewell(self, message: str) -> bool:
        """Check if message is a farewell"""
        for pattern in self.farewell_patterns:
            if re.search(pattern, message, re.IGNORECASE):
                return True
        return False
    
    def _get_greeting_response(self) -> str:
        """Return a greeting response"""
        greetings = [
            "Hello! Welcome to our college chatbot. How can I help you today?",
            "Hi there! I'm here to answer your questions about our college. What would you like to know?",
            "Greetings! I'm your virtual assistant for college information. How may I assist you?",
            "Hello! Feel free to ask me about admissions, courses, fees, or campus life!"
        ]
        return random.choice(greetings)
    
    def _get_farewell_response(self) -> str:
        """Return a farewell response"""
        farewells = [
            "Thank you for using our college chatbot! Have a great day!",
            "Goodbye! Feel free to reach out anytime if you have more questions.",
            "You're welcome! Best of luck with your college journey!",
            "Thank you! Don't hesitate to contact us if you need more information."
        ]
        return random.choice(farewells)
    
    def _find_best_response(self, message: str) -> str:
        """Find the best response based on keywords and context"""
        # Define keyword mappings
        keyword_mapping = {
            'admissions': ['admission', 'apply', 'application', 'entrance', 'requirement', 'deadline', 'eligible'],
            'courses': ['course', 'program', 'degree', 'major', 'subject', 'curriculum', 'undergraduate', 'graduate'],
            'fees': ['fee', 'cost', 'tuition', 'payment', 'scholarship', 'financial', 'money', 'price'],
            'campus': ['campus', 'facility', 'library', 'hostel', 'accommodation', 'housing', 'location', 'activities']
        }
        
        # Count keyword matches for each category
        category_scores = {}
        for category, keywords in keyword_mapping.items():
            score = sum(1 for keyword in keywords if keyword in message)
            if score > 0:
                category_scores[category] = score
        
        if not category_scores:
            return None
        
        # Get the category with highest score
        best_category = max(category_scores, key=category_scores.get)
        
        # Find specific subcategory within the best category
        if best_category in self.knowledge_base:
            subcategory_data = self.knowledge_base[best_category]
            
            # Look for specific subcategory matches
            for subcategory, content in subcategory_data.items():
                if any(word in message for word in subcategory.split()):
                    return content
                
            # If no specific subcategory found, return general info
            if 'general' in subcategory_data:
                return subcategory_data['general']
            else:
                # Return first available subcategory
                return list(subcategory_data.values())[0]
        
        return None
    
    def _get_default_response(self) -> str:
        """Return default response when no match is found"""
        default_responses = [
            "I'm sorry, I didn't quite understand that. Could you please rephrase your question?",
            "I don't have specific information about that. Could you ask about admissions, courses, fees, or campus life?",
            "Let me help you with that. Try asking about our admission process, available courses, fee structure, or campus facilities.",
            "I'm here to help with college-related questions. What would you like to know about admissions, academics, or campus life?"
        ]
        return random.choice(default_responses)
    
    def get_available_topics(self) -> List[str]:
        """Return list of available topics"""
        return [
            "Admissions Process",
            "Course Information",
            "Fee Structure",
            "Campus Facilities",
            "Contact Information",
            "Scholarships",
            "Housing & Accommodation"
        ]