import json
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Load customer data from JSON file
def load_customers():
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')
    try:
        with open(data_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

CUSTOMERS = load_customers()

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/customers', methods=['GET'])
def get_customers():
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    start = (page - 1) * limit
    end = start + limit
    
    paginated_data = CUSTOMERS[start:end]
    
    return jsonify({
        "data": paginated_data,
        "total": len(CUSTOMERS),
        "page": page,
        "limit": limit
    }), 200

@app.route('/api/customers/<string:customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = next((c for c in CUSTOMERS if str(c['customer_id']) == customer_id), None)
    if customer:
        return jsonify(customer), 200
    return jsonify({"error": "Customer not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
