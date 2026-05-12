from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/command', methods=['POST'])
def handle_command():
    data = request.get_json()
    mode = data.get("mode", "")

    # Handle different modes
    if mode == "takeoff":
        print("Drone is taking off")
        return jsonify({"status": "success", "mode": "takeoff"})
    elif mode == "land":
        print("Drone is landing")
        return jsonify({"status": "success", "mode": "land"})
    elif mode == "Birds Eye Mode":
        print("Bird's Eye Mode activated")
        return jsonify({"status": "success", "mode": "Bird's Eye Mode"})
    elif mode == "Hover Mode":
        print("Hover Mode activated")
        return jsonify({"status": "success", "mode": "Hover Mode"})
    elif mode == "AI Assist":
        print("AI Assist activated")
        return jsonify({"status": "success", "mode": "AI Assist"})
    elif mode == "Manual":
        print("Manual Mode activated")
        return jsonify({"status": "success", "mode": "Manual"})
    else:
        return jsonify({"status": "error", "message": "Unknown mode"}), 400

if __name__== '__main__':
    app.run(host='0.0.0.0', port=5000)  # Replace with appropriate IP and port