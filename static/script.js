// DOM Elements
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const typingIndicator = document.getElementById('typingIndicator');
const loadingOverlay = document.getElementById('loadingOverlay');
const clearChatBtn = document.getElementById('clearChat');
const toggleTopicsBtn = document.getElementById('toggleTopics');
const topicsPanel = document.getElementById('topicsPanel');

// State management
let isTyping = false;
let messageHistory = [];

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
    loadChatHistory();
    focusInput();
});

// Event Listeners
function initializeEventListeners() {
    // Send message events
    sendButton.addEventListener('click', handleSendMessage);
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendMessage();
        }
    });

    // Input validation
    messageInput.addEventListener('input', function() {
        const message = this.value.trim();
        sendButton.disabled = message.length === 0 || isTyping;
        
        // Auto-resize input if needed
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 120) + 'px';
    });

    // Clear chat
    clearChatBtn.addEventListener('click', function() {
        if (confirm('Are you sure you want to clear the chat history?')) {
            clearChat();
        }
    });

    // Toggle topics panel
    toggleTopicsBtn.addEventListener('click', function() {
        topicsPanel.classList.toggle('hidden');
        const icon = this.querySelector('i');
        icon.classList.toggle('fa-list');
        icon.classList.toggle('fa-times');
    });

    // Topic cards
    document.querySelectorAll('.topic-card').forEach(card => {
        card.addEventListener('click', function() {
            const topic = this.dataset.topic;
            const messages = getTopicMessages(topic);
            const randomMessage = messages[Math.floor(Math.random() * messages.length)];
            messageInput.value = randomMessage;
            focusInput();
            topicsPanel.classList.add('hidden');
            document.querySelector('#toggleTopics i').classList.replace('fa-times', 'fa-list');
        });
    });

    // Quick action buttons
    document.querySelectorAll('.quick-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const message = this.dataset.message;
            messageInput.value = message;
            focusInput();
        });
    });

    // Auto-scroll to bottom when new messages arrive
    const observer = new MutationObserver(function() {
        scrollToBottom();
    });
    observer.observe(chatMessages, { childList: true });
}

// Handle sending messages
async function handleSendMessage() {
    const message = messageInput.value.trim();
    
    if (!message || isTyping) return;

    // Disable input while processing
    setTypingState(true);
    
    // Add user message to chat
    addMessage(message, 'user');
    messageInput.value = '';
    
    // Save to history
    messageHistory.push({ type: 'user', content: message, timestamp: new Date() });
    saveChatHistory();

    try {
        // Show typing indicator
        showTypingIndicator();
        
        // Send message to backend
        const response = await sendMessageToBot(message);
        
        // Hide typing indicator
        hideTypingIndicator();
        
        // Add bot response
        addMessage(response.response, 'bot');
        
        // Save bot response to history
        messageHistory.push({ 
            type: 'bot', 
            content: response.response, 
            timestamp: new Date() 
        });
        saveChatHistory();
        
    } catch (error) {
        hideTypingIndicator();
        addMessage('Sorry, I encountered an error. Please try again.', 'bot', true);
        console.error('Chat error:', error);
    } finally {
        setTypingState(false);
        focusInput();
    }
}

// Send message to backend
async function sendMessageToBot(message) {
    const response = await fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: message })
    });

    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
}

// Add message to chat
function addMessage(content, sender, isError = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const currentTime = new Date().toLocaleTimeString([], {
        hour: '2-digit',
        minute: '2-digit'
    });

    const avatarIcon = sender === 'bot' ? 'fa-graduation-cap' : 'fa-user';
    
    messageDiv.innerHTML = `
        <div class="message-avatar">
            <i class="fas ${avatarIcon}"></i>
        </div>
        <div class="message-content">
            <div class="message-text ${isError ? 'error-message' : ''}">
                ${formatMessageContent(content)}
            </div>
            <div class="message-time">${currentTime}</div>
        </div>
    `;

    chatMessages.appendChild(messageDiv);
    scrollToBottom();
    
    // Add animation
    messageDiv.style.opacity = '0';
    messageDiv.style.transform = 'translateY(20px)';
    
    requestAnimationFrame(() => {
        messageDiv.style.transition = 'all 0.3s ease';
        messageDiv.style.opacity = '1';
        messageDiv.style.transform = 'translateY(0)';
    });
}

// Format message content
function formatMessageContent(content) {
    // Convert URLs to links
    const urlPattern = /(https?:\/\/[^\s]+)/g;
    content = content.replace(urlPattern, '<a href="$1" target="_blank" rel="noopener">$1</a>');
    
    // Convert email addresses to mailto links
    const emailPattern = /([a-zA-Z0-9._-]+@[a-zA-Z0-9._-]+\.[a-zA-Z0-9_-]+)/g;
    content = content.replace(emailPattern, '<a href="mailto:$1">$1</a>');
    
    // Convert phone numbers to tel links
    const phonePattern = /(\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4})/g;
    content = content.replace(phonePattern, '<a href="tel:$1">$1</a>');
    
    // Convert line breaks to HTML
    content = content.replace(/\n/g, '<br>');
    
    return content;
}

// Typing state management
function setTypingState(typing) {
    isTyping = typing;
    sendButton.disabled = typing || messageInput.value.trim().length === 0;
    messageInput.disabled = typing;
    
    if (typing) {
        sendButton.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
    } else {
        sendButton.innerHTML = '<i class="fas fa-paper-plane"></i>';
    }
}

// Typing indicator
function showTypingIndicator() {
    typingIndicator.classList.remove('hidden');
    scrollToBottom();
}

function hideTypingIndicator() {
    typingIndicator.classList.add('hidden');
}

// Utility functions
function scrollToBottom() {
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 100);
}

function focusInput() {
    setTimeout(() => {
        messageInput.focus();
    }, 100);
}

function clearChat() {
    // Keep only the welcome message
    const messages = chatMessages.querySelectorAll('.message');
    for (let i = 1; i < messages.length; i++) {
        messages[i].remove();
    }
    
    messageHistory = [];
    saveChatHistory();
    focusInput();
}

// Topic-based message suggestions
function getTopicMessages(topic) {
    const topicMessages = {
        admissions: [
            "What are the TNEA admission requirements for Kongu Engineering College?",
            "When is the admission deadline for management quota?",
            "How do I apply for admission to Kongu Engineering College?",
            "What documents are required for admission?",
            "Tell me about lateral entry admission process",
            "What is the management quota fee structure?"
        ],
        courses: [
            "What B.E/B.Tech courses are available at Kongu Engineering College?",
            "Tell me about Computer Science and Engineering program",
            "What are the specializations in M.E programs?",
            "How long is the B.E program duration?",
            "What is the most popular engineering branch at Kongu?",
            "Tell me about Information Technology course"
        ],
        fees: [
            "What are the TNEA quota fees at Kongu Engineering College?",
            "Tell me about management quota fees",
            "What scholarships are available for students?",
            "What are the hostel fees and charges?",
            "Are there any fee concessions available?",
            "What is the total cost for 4 years B.E program?"
        ],
        campus: [
            "Tell me about campus facilities at Kongu Engineering College",
            "What activities are available on campus?",
            "Tell me about the library and labs",
            "What sports facilities are available?",
            "Tell me about the campus infrastructure",
            "What is the campus environment like?"
        ],
        hostel: [
            "What are the hostel facilities at Kongu Engineering College?",
            "How much does hostel accommodation cost?",
            "Are AC rooms available in hostel?",
            "What food is served in the mess?",
            "Tell me about boys and girls hostel facilities",
            "What are the hostel rules and timings?"
        ],
        location: [
            "How to reach Kongu Engineering College from Erode?",
            "What is the exact location of Kongu Engineering College?",
            "Are college buses available from Erode?",
            "Which is the nearest railway station to college?",
            "How far is the college from Coimbatore airport?",
            "Tell me about transportation facilities"
        ],
        placement: [
            "What is the placement record of Kongu Engineering College?",
            "Which companies visit for campus recruitment?",
            "What is the average placement package?",
            "Tell me about internship opportunities",
            "How is the placement cell at Kongu Engineering College?",
            "What training is provided for placements?"
        ],
        contact: [
            "What is the phone number of Kongu Engineering College?",
            "What is the admission office contact details?",
            "What is the college email address?",
            "What are the college office hours?",
            "How can I contact the principal's office?",
            "What is the postal address of the college?"
        ]
    };
    
    return topicMessages[topic] || ["Tell me more about Kongu Engineering College"];
}

// Local storage for chat history
function saveChatHistory() {
    try {
        const historyToSave = messageHistory.slice(-50); // Keep last 50 messages
        const historyData = {
            messages: historyToSave,
            timestamp: new Date().getTime()
        };
        // Note: Using in-memory storage only as localStorage is not supported
        window.chatHistory = historyData;
    } catch (error) {
        console.warn('Could not save chat history:', error);
    }
}

function loadChatHistory() {
    try {
        const historyData = window.chatHistory;
        if (historyData) {
            const age = new Date().getTime() - historyData.timestamp;
            // Load history if it's less than 24 hours old
            if (age < 24 * 60 * 60 * 1000) {
                messageHistory = historyData.messages || [];
                
                // Rebuild chat from history
                messageHistory.forEach(msg => {
                    if (msg.type !== 'bot' || chatMessages.children.length === 1) {
                        addMessage(msg.content, msg.type);
                    }
                });
            }
        }
    } catch (error) {
        console.warn('Could not load chat history:', error);
        messageHistory = [];
    }
}

// Error handling for network issues
window.addEventListener('online', function() {
    addMessage('Connection restored! You can continue chatting.', 'bot');
});

window.addEventListener('offline', function() {
    addMessage('Connection lost. Please check your internet connection.', 'bot', true);
});

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + K to focus input
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        focusInput();
    }
    
    // Escape to close topics panel
    if (e.key === 'Escape' && !topicsPanel.classList.contains('hidden')) {
        topicsPanel.classList.add('hidden');
        document.querySelector('#toggleTopics i').classList.replace('fa-times', 'fa-list');
    }
});

// Prevent form submission on enter in input
messageInput.addEventListener('keydown', function(e) {
    if (e.key === 'Enter' && e.shiftKey) {
        // Allow Shift+Enter for new lines
        return;
    }
});

// Auto-hide topics panel when clicking outside
document.addEventListener('click', function(e) {
    if (!topicsPanel.contains(e.target) && 
        !toggleTopicsBtn.contains(e.target) && 
        !topicsPanel.classList.contains('hidden')) {
        
        topicsPanel.classList.add('hidden');
        document.querySelector('#toggleTopics i').classList.replace('fa-times', 'fa-list');
    }
});