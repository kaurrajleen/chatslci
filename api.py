from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import logging

# Import your SLCI data
from slci_data import SLCI_KNOWLEDGE_BASE, KEYWORD_RESPONSES

# Setup
logging.basicConfig(level=logging.INFO)
app = Flask(__name__)
CORS(app)

# Initialize LLM
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
llm = None

if GROQ_API_KEY:
    try:
        from langchain_groq import ChatGroq
        llm = ChatGroq(
            api_key=GROQ_API_KEY,
            model="llama-3.1-8b-instant",
            temperature=0.3
        )
        logging.info("✅ LLM initialized successfully")
    except ImportError:
        logging.warning("❌ langchain-groq not available")

def get_bot_response(user_message):
    """Smart response using SLCI knowledge base"""
    user_message_lower = user_message.lower()
    
    # Check for exact keyword matches first
    for keyword, response_key in KEYWORD_RESPONSES.items():
        if keyword in user_message_lower:
            return SLCI_KNOWLEDGE_BASE.get(response_key, "I'm here to help with SLCI services!")
    
    # Check for partial matches in knowledge base
    for key, response in SLCI_KNOWLEDGE_BASE.items():
        if any(word in user_message_lower for word in key.split('_')):
            return response
    
    # If LLM available, use it for complex queries
    if llm:
        try:
            prompt = f"""You are Tara, a helpful AI assistant for SLCI (Staffing & Labour Compliance India). 
            Use this knowledge base to answer accurately:
            
            {SLCI_KNOWLEDGE_BASE}
            
            User Question: {user_message}
            
            Provide a helpful, professional response based on the knowledge above:"""
            
            response = llm.invoke(prompt)
            return response.content
        except Exception as e:
            logging.error(f"LLM error: {e}")
    
    # Default response with suggestions
    return """I'm Tara from SLCI! I can help you with:

• Labour Law Compliance & Auditing
• ESI & EPF Services  
• HR Consulting & Policies
• Payroll Management
• Legal Consultancy
• Business Advisory

You can also contact us directly:
📞 +91 9999329153 | ✉️ contact@slci.in

What specific service are you interested in?"""

# Routes
@app.route('/')
def home():
    return jsonify({
        "message": "SLCI Chatbot API - Deployed on Vercel! 🚀",
        "status": "active", 
        "llm_available": llm is not None,
        "data_source": "SLCI Knowledge Base",
        "endpoints": {
            "chat": "POST /chat",
            "health": "GET /health"
        }
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "llm": "available" if llm else "unavailable",
        "knowledge_base": "loaded"
    })

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        user_message = data.get("message", "").strip()
        session_id = data.get("session_id", "default-session")
        
        if not user_message:
            return jsonify({"error": "Message is required"}), 400
        
        # Get intelligent response
        bot_response = get_bot_response(user_message)
        
        return jsonify({
            "reply": bot_response,
            "session_id": session_id,
            "status": "success"
        })
        
    except Exception as e:
        logging.error(f"Chat error: {e}")
        return jsonify({
            "error": "Internal server error",
            "reply": "Sorry, I'm experiencing technical issues. Please try again later."
        }), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)