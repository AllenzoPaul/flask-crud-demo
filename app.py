from flask import Flask, request, jsonify, abort
import logging
from logging.handlers import RotatingFileHandler
import itertools
from datetime import datetime

app = Flask(__name__)

# In-memory store: {id: {"id": id, "name": ..., "description": ..., "created_at": ...}}
STORE = {}
id_counter = itertools.count(1)  # thread-safe-ish id generator for demo

# Logging setup: console + rotating file
formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(name)s - %(message)s'
)
handler = RotatingFileHandler('app.log', maxBytes=1_000_000, backupCount=3)
handler.setFormatter(formatter)
handler.setLevel(logging.INFO)

app.logger.setLevel(logging.INFO)
app.logger.addHandler(handler)

@app.before_request
def log_request_info():
    app.logger.info("Incoming request: %s %s from %s body=%s",
                    request.method, request.path, request.remote_addr, request.get_data(as_text=True))

@app.route('/')
def index():
    return jsonify({
        "message": "Flask CRUD API (in-memory). See /items"
    })

# Create item
@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json(silent=True)
    if not data or 'name' not in data:
        app.logger.warning("Bad request to create_item: missing name")
        abort(400, description="JSON body required with at least 'name' field")
    new_id = next(id_counter)
    item = {
        "id": new_id,
        "name": data['name'],
        "description": data.get('description', ''),
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    STORE[new_id] = item
    app.logger.info("Created item %s", item)
    return jsonify(item), 201

# Read all items
@app.route('/items', methods=['GET'])
def list_items():
    return jsonify(list(STORE.values()))

# Read single item
@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = STORE.get(item_id)
    if not item:
        app.logger.warning("Item %s not found", item_id)
        abort(404, description="Item not found")
    return jsonify(item)

# Update item (replace fields)
@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    item = STORE.get(item_id)
    if not item:
        app.logger.warning("Item %s not found for update", item_id)
        abort(404, description="Item not found")
    data = request.get_json(silent=True)
    if not data:
        app.logger.warning("Bad request to update_item: no JSON")
        abort(400, description="JSON body required")
    item['name'] = data.get('name', item['name'])
    item['description'] = data.get('description', item['description'])
    item['updated_at'] = datetime.utcnow().isoformat() + "Z"
    STORE[item_id] = item
    app.logger.info("Updated item %s", item)
    return jsonify(item)

# Delete item
@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    item = STORE.pop(item_id, None)
    if not item:
        app.logger.warning("Item %s not found for delete", item_id)
        abort(404, description="Item not found")
    app.logger.info("Deleted item id=%s", item_id)
    return jsonify({"deleted": item_id})

# Simple health endpoint
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    # For local dev only. In lab just run: python app.py or flask run (instructions in README)
    app.run(host='0.0.0.0', port=5000, debug=False)
