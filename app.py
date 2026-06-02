from flask import Flask, render_template, request, jsonify
import os
import openai

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'safety-first-secret')

# Pre-populated local safety data
ALERTS_DATA = [
    {
        "title": "Fake WhatsApp Part-Time Job Offers",
        "severity": "High",
        "description": "Scammers are sending messages offering ₹5,000/day for liking YouTube videos. They eventually ask you to deposit money into a 'crypto wallet' to unlock higher earnings.",
        "action": "Block the number immediately. Never pay money to secure a job."
    },
    {
        "title": "UPI 'Receive Money' Scam",
        "severity": "Critical",
        "description": "Fraudsters send a UPI payment request claiming you won a lottery or a refund. They ask you to enter your UPI PIN to 'receive' the money.",
        "action": "Remember: You NEVER need to enter your UPI PIN to receive money. Only to pay."
    },
    {
        "title": "Fake Courier/Delivery OTP Scam",
        "severity": "Medium",
        "description": "A delivery person calls claiming they are outside with a package you didn't order. They ask for an OTP sent to your phone to 'cancel' the delivery.",
        "action": "Never share an OTP with anyone at the door unless you are explicitly tracking an active order."
    }
]

SAFETY_TIPS = [
    {"category": "Passwords", "tip": "Use a unique password for your primary email and bank accounts. Turn on Two-Factor Authentication (2FA)."},
    {"category": "Reporting", "tip": "If you are a victim of cyber fraud, report it within the golden hour by calling the National Cybercrime Helpline at 1930."},
    {"category": "Links", "tip": "Check URLs carefully. Scammers use lookalike domains like 'biog-india.com' instead of official banking links."}
]

# OpenAI Chatbot Configuration
openai.api_key = os.environ.get("OPENAI_API_KEY")

def get_bot_response(user_message):
    system_prompt = (
        "You are a Digital Safety and Wellbeing Virtual Assistant. Provide concise, "
        "accurate advice about online scams and cyber threats in India. If a user asks "
        "about anything unrelated to digital safety, politely guide them back to the topic."
    )
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.3,
            max_tokens=150
        )
        return response.choices[0].message['content'].strip()
    except Exception:
        return "I am currently offline, but remember: never share your OTP or UPI PIN with anyone. Call 1930 to report fraud immediately."

# Routes
@app.route('/')
def home():
    return render_template('index.html', alerts=ALERTS_DATA)

@app.route('/learn')
def learn():
    return render_template('learn.html', tips=SAFETY_TIPS)

@app.route('/chat')
def chat_page():
    return render_template('chat.html')

@app.route('/api/chat', methods=['POST'])
def chat_api():
    data = request.json
    user_message = data.get('message', '')
    bot_reply = get_bot_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == '__main__':
    app.run(debug=True)