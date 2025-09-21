import json
import re
from difflib import get_close_matches
from typing import List, Dict, Any
import random

class KonguChatbotEngine:
    """
    Specialized chatbot engine for Kongu Engineering College, Erode
    Handles natural language processing and response generation for
    college-specific queries including TNEA admissions, B.E/B.Tech programs,
    hostel facilities, and Erode location information
    """
    
    def __init__(self):
        self.knowledge_base = self._load_kongu_knowledge_base()
        self.conversation_history = []
        self.college_name = "Kongu Engineering College"
        self.location = "Perundurai, Erode"
        
        # Kongu-specific greeting patterns
        self.greeting_patterns = [
            r'\b(hi|hello|hey|greetings|good morning|good afternoon|good evening|vanakkam)\b',
            r'\b(what\'s up|how are you|howdy)\b',
            r'\b(kongu|kec|engineering college)\b.*\b(hi|hello)\b'
        ]
        
        # Kongu-specific farewell patterns
        self.farewell_patterns = [
            r'\b(bye|goodbye|see you|farewell|thanks|thank you|nandri)\b',
            r'\b(that\'s all|no more questions|i\'m done)\b',
            r'\b(join kongu|see you at kongu|admission confirmed)\b'
        ]
    
    def _load_kongu_knowledge_base(self) -> Dict[str, Any]:
        """Load the Kongu Engineering College knowledge base from JSON file"""
        try:
            with open('knowledge_base.json', 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            # Return default Kongu knowledge base if file not found
            return self._get_default_kongu_knowledge_base()
    
    def _get_default_kongu_knowledge_base(self) -> Dict[str, Any]:
        """Return a default knowledge base for Kongu Engineering College"""
        return {
            "admissions": {
                "requirements": "For Kongu Engineering College admission: Pass 10+2 with Physics, Chemistry, Mathematics. TNEA rank for government seats. Minimum 60% aggregate. Contact: +91-4294-226602",
                "tnea": "TNEA (Tamil Nadu Engineering Admissions) counseling usually happens in June-July. Government quota fees around ₹63,000/year.",
                "management": "Management quota admission available. Fees range from ₹1,50,000 to ₹2,50,000 per year depending on branch.",
                "contact": "Admissions Office: +91-4294-226602, admission@kongu.ac.in"
            },
            "courses": {
                "btech": "B.E/B.Tech programs: CSE, ECE, EEE, Mechanical, Civil, IT, Automobile, Biomedical, Chemical Engineering",
                "duration": "All B.E/B.Tech programs are 4 years (8 semesters). M.E/M.Tech programs are 2 years.",
                "popular": "Most popular branches: Computer Science, Electronics and Communication, Information Technology"
            },
            "location": {
                "address": "Kongu Engineering College, Perundurai, Erode - 638060, Tamil Nadu",
                "transport": "15 km from Erode city. College buses available. Nearest railway: Perundurai (2 km)",
                "airports": "Coimbatore Airport (60 km), Salem Airport (80 km)"
            },
            "contact": {
                "phone": "+91-4294-226602",
                "email": "info@kongu.ac.in",
                "admission_email": "admission@kongu.ac.in",
                "address": "Perundurai, Erode - 638060, Tamil Nadu"
            }
        }
    
    def get_response(self, user_message: str) -> str:
        """Generate response based on user message for Kongu Engineering College queries"""
        user_message = user_message.lower().strip()
        
        # Add to conversation history
        self.conversation_history.append(user_message)
        
        # Check for greetings
        if self._is_greeting(user_message):
            return self._get_kongu_greeting_response()
        
        # Check for farewells
        if self._is_farewell(user_message):
            return self._get_kongu_farewell_response()
        
        # Find best matching response
        response = self._find_kongu_best_response(user_message)
        
        if response:
            return response
        else:
            return self._get_kongu_default_response()
    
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
    
    def _get_kongu_greeting_response(self) -> str:
        """Return a Kongu Engineering College specific greeting response"""
        greetings = [
            "🎓 Welcome to Kongu Engineering College, Erode! I'm your virtual assistant. How can I help you with admissions, courses, or campus information?",
            "Vanakkam! 🙏 I'm here to help you with information about Kongu Engineering College. Ask me about TNEA admissions, B.E/B.Tech programs, or campus facilities!",
            "Hello! 👋 Welcome to Kongu Engineering College chatbot. I can help you with admission procedures, fee structure, hostel facilities, and more!",
            "Greetings from Kongu Engineering College, Perundurai! 🏛️ How can I assist you today with your engineering education queries?"
        ]
        return random.choice(greetings)
    
    def _get_kongu_farewell_response(self) -> str:
        """Return a Kongu Engineering College specific farewell response"""
        farewells = [
            "Thank you for your interest in Kongu Engineering College! 🎓 For more information, call +91-4294-226602. Best wishes for your engineering journey!",
            "Goodbye! 👋 Hope to see you at Kongu Engineering College campus soon. Contact us at admission@kongu.ac.in for any further queries!",
            "Thanks for using Kongu Assistant! 🙏 Feel free to visit our campus at Perundurai, Erode. Good luck with your admissions!",
            "All the best! 🌟 Kongu Engineering College looks forward to welcoming you. Don't hesitate to contact us for any assistance!"
        ]
        return random.choice(farewells)
    
    def _find_kongu_best_response(self, message: str) -> str:
        """Find the best response based on Kongu-specific keywords and context"""
        # Enhanced keyword mappings for Kongu Engineering College
        keyword_mapping = {
            'admissions': ['admission', 'tnea', 'apply', 'application', 'entrance', 'requirement', 'deadline', 'eligible', 'management', 'quota', 'counseling', 'rank'],
            'courses': ['course', 'program', 'degree', 'major', 'subject', 'curriculum', 'btech', 'be', 'cse', 'ece', 'eee', 'mechanical', 'civil', 'it', 'computer', 'electronics'],
            'fees': ['fee', 'cost', 'tuition', 'payment', 'scholarship', 'financial', 'money', 'price', 'rupees', 'government', 'management'],
            'campus': ['campus', 'facility', 'library', 'lab', 'laboratory', 'infrastructure', 'building', 'auditorium', 'sports', 'gym'],
            'hostel': ['hostel', 'accommodation', 'housing', 'mess', 'room', 'boarding', 'lodge', 'stay', 'residential'],
            'location': ['location', 'address', 'reach', 'transport', 'bus', 'train', 'erode', 'perundurai', 'distance', 'travel', 'route'],
            'placement': ['placement', 'job', 'career', 'company', 'recruitment', 'package', 'salary', 'internship', 'training'],
            'contact': ['contact', 'phone', 'email', 'number', 'call', 'office', 'address', 'principal', 'admission']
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
        
        # Handle location-specific queries
        if 'erode' in message or 'perundurai' in message or 'reach' in message:
            return self._get_location_response()
        
        # Handle TNEA specific queries
        if 'tnea' in message or 'government' in message and 'quota' in message:
            return self._get_tnea_response()
        
        # Handle hostel specific queries  
        if 'hostel' in message or 'mess' in message or 'accommodation' in message:
            return self._get_hostel_response()
        
        # Find specific subcategory within the best category
        if best_category in self.knowledge_base:
            subcategory_data = self.knowledge_base[best_category]
            
            # Look for specific subcategory matches
            for subcategory, content in subcategory_data.items():
                if any(word in message for word in subcategory.split()):
                    return content
                
            # Return first available subcategory for the category
            return list(subcategory_data.values())[0]
        
        return None
    
    def _get_location_response(self) -> str:
        """Get location and transportation specific response"""
        return ("📍 Kongu Engineering College is located at Perundurai, Erode - 638060, Tamil Nadu. "
                "🚌 It's 15 km from Erode city with regular college bus services. "
                "🚂 Nearest railway station: Perundurai (2 km from campus). "
                "✈️ Airports: Coimbatore (60 km), Salem (80 km). "
                "Contact transport office for bus route details.")
    
    def _get_tnea_response(self) -> str:
        """Get TNEA specific admission response"""
        return ("🎓 TNEA (Tamil Nadu Engineering Admissions) counseling for Kongu Engineering College: "
                "📅 Usually conducted in June-July by Anna University. "
                "💰 Government quota fees: ₹63,000 per year. "
                "📋 Requirements: Valid TNEA rank, 60% in 12th with PCM. "
                "📞 For TNEA guidance, contact: +91-4294-226602")
    
    def _get_hostel_response(self) -> str:
        """Get hostel and accommodation specific response"""
        return ("🏠 Kongu Engineering College Hostel Facilities: "
                "👦 Boys Hostel: ₹45,000/year | 👧 Girls Hostel: ₹50,000/year "
                "❄️ AC rooms available at additional ₹15,000/year. "
                "🍽️ Includes mess charges with South & North Indian food. "
                "🛡️ 24/7 security, Wi-Fi, common areas, study rooms. "
                "📞 Contact: +91-4294-226602 for hostel admission.")
    
    def _get_kongu_default_response(self) -> str:
        """Return default response when no match is found for Kongu queries"""
        default_responses = [
            "I'd be happy to help you with information about Kongu Engineering College! Could you please ask about admissions, courses, fees, campus facilities, or hostel information?",
            "I specialize in Kongu Engineering College information. Try asking about TNEA admissions, B.E/B.Tech programs, fee structure, or campus facilities in Erode.",
            "Let me help you with Kongu Engineering College queries! Ask me about admission procedures, engineering courses, hostel facilities, or how to reach our Perundurai campus.",
            "I'm here to assist with Kongu Engineering College information. What would you like to know about our admission process, academic programs, or campus life?"
        ]
        return random.choice(default_responses)
    
    def get_kongu_topics(self) -> List[str]:
        """Return list of topics specific to Kongu Engineering College"""
        return [
            "TNEA Admissions & Management Quota",
            "B.E/B.Tech Engineering Programs", 
            "Fee Structure & Scholarships",
            "Campus Facilities & Infrastructure",
            "Hostel & Mess Facilities",
            "Location & Transportation from Erode",
            "Placement & Career Opportunities",
            "Contact Information & Office Hours"
        ]
    
    def get_contact_details(self) -> Dict[str, str]:
        """Return Kongu Engineering College contact information"""
        return {
            "college_name": "Kongu Engineering College",
            "phone": "+91-4294-226602",
            "admission_phone": "+91-4294-226600",
            "email": "info@kongu.ac.in",
            "admission_email": "admission@kongu.ac.in",
            "address": "Perundurai, Erode - 638060, Tamil Nadu, India",
            "fax": "+91-4294-226666",
            "website": "www.kongu.ac.in",
            "established": "1984"
        }
    
    def get_engineering_programs(self) -> List[Dict[str, str]]:
        """Return list of B.E/B.Tech programs at Kongu Engineering College"""
        return [
            {"code": "CSE", "name": "Computer Science and Engineering", "duration": "4 years"},
            {"code": "ECE", "name": "Electronics and Communication Engineering", "duration": "4 years"},
            {"code": "EEE", "name": "Electrical and Electronics Engineering", "duration": "4 years"},
            {"code": "MECH", "name": "Mechanical Engineering", "duration": "4 years"},
            {"code": "CIVIL", "name": "Civil Engineering", "duration": "4 years"},
            {"code": "IT", "name": "Information Technology", "duration": "4 years"},
            {"code": "AUTO", "name": "Automobile Engineering", "duration": "4 years"},
            {"code": "BME", "name": "Biomedical Engineering", "duration": "4 years"},
            {"code": "CHEM", "name": "Chemical Engineering", "duration": "4 years"},
            {"code": "TEXTILE", "name": "Textile Technology", "duration": "4 years"},
            {"code": "FASHION", "name": "Fashion Technology", "duration": "4 years"},
            {"code": "FOOD", "name": "Food Technology", "duration": "4 years"}
        ]