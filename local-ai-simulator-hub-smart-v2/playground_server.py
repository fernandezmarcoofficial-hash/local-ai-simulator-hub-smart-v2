cat > playground_server.py <<'EOF'
from flask import Flask, request, jsonify
import json, os

app = Flask(__name__)
endpoints = {}

@app.route('/create_endpoint', methods=['POST'])
def create_endpoint():
    data = request.json or {}
    path = data.get('path')
    response = data.get('response', {'ok': True})
    if not path:
        return jsonify({'error':'path required'}), 400
    endpoints[path] = response
    return jsonify({'status':'created', 'path': path})

@app.route('/list_endpoints', methods=['GET'])
def list_endpoints():
    return jsonify({'endpoints': list(endpoints.keys())})

@app.route('/call/<path:path>', methods=['GET','POST'])
def call_endpoint(path):
    resp = endpoints.get('/' + path)
    if resp is None:
        return jsonify({'error':'not found'}), 404
    return jsonify({'path': '/' + path, 'response': resp})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='127.0.0.1', port=port)
EOF

