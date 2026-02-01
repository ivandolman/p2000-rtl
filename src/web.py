from flask import Flask, render_template, jsonify, request
import logging

# Shared state
MESSAGES = []
MAX_MESSAGES = 2000

app = Flask(__name__, template_folder='../templates', static_folder='../static')

# Disable Flask banner
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

def add_message(message):
    global MESSAGES
    MESSAGES.insert(0, message.to_dict())
    if len(MESSAGES) > MAX_MESSAGES:
        MESSAGES.pop()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/messages')
def get_messages():
    # Basic filtering
    service = request.args.get('service')
    priority = request.args.get('priority')
    city = request.args.get('city')
    limit = int(request.args.get('limit', 100))
    
    filtered = MESSAGES
    
    if service:
        filtered = [m for m in filtered if m['service'] == service]
    if priority:
        filtered = [m for m in filtered if m['priority'] == priority]
    if city:
        filtered = [m for m in filtered if m['city'] and city.lower() in m['city'].lower()]
        
    return jsonify(filtered[:limit])

@app.route('/api/stats')
def get_stats():
    # Simple counts
    total = len(MESSAGES)
    services = {}
    for m in MESSAGES:
        s = m['service'] or "Unknown"
        services[s] = services.get(s, 0) + 1
    
    return jsonify({
        "total": total,
        "services": services
    })
