# slci_data.py - Complete SLCI knowledge base (FAISS ke bina)

SLCI_KNOWLEDGE_BASE = {
    "greeting": "Hey there! 👋 I'm Tara, your SLCI assistant. How can I help?",
    
    "about": "SLCI (Staffing & Labour Compliance India) is the leading and most reliable legal consultation firm. We help clients achieve their goals by providing high quality, ethically sound legal counsel and strategic advice. We have a reputed team of trained & experienced members working under the guidance of Mr. S.K. Sharma.",
    
    "services": """We offer comprehensive business solutions:

📊 **Compliance Services:**
• ESI & EPF Compliance
• Labour Law Compliances  
• Statutory Auditing
• Payroll Compliance

👥 **HR Solutions:**
• HR Consulting
• Staffing & Recruitment
• HR Policy Development
• Grievance Management

🔍 **Advisory Services:**
• Legal Consultancy
• Risk Assessment (AD Plan - Audit to De-Risk)
• Due Diligence
• Strategic Business Advisory""",

    "labour_law": """**Labour Law Compliance:**
Labour law is a sensitive subject that can lead to multiple ramifications if not complied. There is an innate lack of awareness in terms of Standard Operating Procedures (SOPs), technical knowledge. With an experience of over three decades, we at SLCI have detailed and in-depth knowledge of the subject with dedicated teams to effectively and efficiently resolve your problems.

We implement the 'AD plan' (Audit to De-Risk) so you as a company/Business Owner can focus on core activities.""",

    "auditing": """**Statutory Auditing:**
Fact: There are 117 labour laws applicable on your company. Mere ignorance of not keeping records can cost you millions. You might be paying 10-50 times more than what is prescribed under law.

We at SLCI uncover risk potentials and anomalies in your business transactions through conducting detailed Audit of your Company for all statutory compliances.""",

    "consultancy": """**Legal Consultancy:**
The number of laws applicable on your company are vast, exhaustive and are amended frequently. Labour laws are technical, which mandate guidance on sensitive issues, and ignorance can lead to prosecution.

As experts with 30+ years experience, SLCI provides practical, viable long-term solutions for strategic development, cost-cutting and compliances.""",

    "hr_consulting": """**HR Consulting:**
A company without elaborate structures and well-defined policies is prone to legal prosecutions. We help with:
• Internal system of checks and balances
• Contingency models for work from home
• Grievance redressal forums
• HR policy formulation

A well thought out HR policy acts as an invisible cloak that optimizes systems and exponentially increases revenues.""",

    "esi_epf": """**ESI & EPF Compliance:**
Common questions we address:
• Do I fall under ESI?
• Am I depositing my EPF on the correct amount?
• Can I optimize my EPF payout?
• Am I fully complying with documentation?

We have in-house experts with high-tech software ensuring 100% compliance. We provide automated tech-driven systems and monthly calendar checklists.""",

    "payroll": """**Payroll Compliance:**
Even slight discrepancies in your wage distribution structure can lead your company into trouble. You may risk facing unwanted legal prosecutions and losing brand value.

We provide optimized, technologically driven payroll solutions that understand your organization needs and provide cost-effective eco-system. Our program has catered to over 1000 clients.""",

    "contact": """**Contact SLCI:**

📞 Phone: +91 9999329153, 011-41609501
✉️ Email: contact@slci.in
📍 Address: 83, DSIDC Complex, Okhla Industrial Area Phase 1, New Delhi - 110020
🌐 Website: https://slci.in

We endeavour to answer all enquiries within 24 hours on business days.""",

    "appointment": "📅 **Book an Appointment:**\nYou can schedule a consultation by calling +91 9999329153 or emailing contact@slci.in.",

    "hours": "🕒 **Office Hours:**\nMonday - Saturday: 9:30 AM to 6:30 PM",

    "founder": "👔 **Founder:** Mr. S.K. Sharma with 38+ years of experience in compliance & HR law.",

    "motto": "💼 **Our Motto:** 'Do Business, Not HR.'",

    "experience": "📚 **Our Experience:**\nOver 38 years of domain expertise in labour law, compliance & HR services. We've catered to clients across India.",

    "emergency": "🚨 **Urgent Assistance:**\nFor immediate legal compliance issues, call +91 9999329153 directly."
}

# Smart keyword matching
KEYWORD_RESPONSES = {
    # Greetings
    "hello": "greeting", "hi": "greeting", "hey": "greeting", "good morning": "greeting", "good afternoon": "greeting",
    
    # About
    "about": "about", "company": "about", "what is slci": "about", "who are you": "about",
    
    # Services
    "service": "services", "offer": "services", "provide": "services", "what do you do": "services",
    
    # Labour Law
    "labour": "labour_law", "compliance": "labour_law", "law": "labour_law", "legal": "labour_law", "statutory": "labour_law",
    
    # Auditing
    "audit": "auditing", "inspection": "auditing", "check": "auditing", "verify": "auditing",
    
    # Consultancy
    "consult": "consultancy", "advice": "consultancy", "guidance": "consultancy", "expert": "consultancy",
    
    # HR
    "hr": "hr_consulting", "human resource": "hr_consulting", "policy": "hr_consulting", "employee": "hr_consulting",
    
    # ESI/EPF
    "esi": "esi_epf", "epf": "esi_epf", "provident": "esi_epf", "insurance": "esi_epf",
    
    # Payroll
    "payroll": "payroll", "salary": "payroll", "wage": "payroll", "payment": "payroll",
    
    # Contact
    "contact": "contact", "email": "contact", "phone": "contact", "call": "contact", "number": "contact", "address": "contact",
    
    # Appointment
    "appointment": "appointment", "meeting": "appointment", "schedule": "appointment", "book": "appointment",
    
    # Hours
    "hour": "hours", "time": "hours", "open": "hours", "close": "hours", "when": "hours",
    
    # Founder
    "founder": "founder", "owner": "founder", "sharma": "founder", "director": "founder",
    
    # Experience
    "experience": "experience", "year": "experience", "since": "experience", "how long": "experience",
    
    # Emergency
    "urgent": "emergency", "emergency": "emergency", "immediate": "emergency", "quick": "emergency"
}