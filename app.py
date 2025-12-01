
from flask import Flask, request, jsonify
from bytez import Bytez

app = Flask(__name__)

# Bytez API Key and Model Initialization
key = "a06e4a99606ba813eff993a49e0c0853" # Using the key from the kernel state
sdk = Bytez(key)
model = sdk.model("Qwen/Qwen3-4B-Instruct-2507")

@app.route('/')
def hello_flask():
    return "Hello, Flask!"

@app.route('/generate_text', methods=['POST'])
def generate_text():
    data = request.get_json()
    if not data or 'prompt' not in data:
        return jsonify({"error": "Missing 'prompt' in request body"}), 400

    user_prompt = data['prompt']
    try:
        output_obj = model.run([
            {
                "role": "user",
                "content": user_prompt
            }
        ])
        generated_text = output_obj.get("output", output_obj).get("content") if isinstance(output_obj, dict) else output_obj.output.get("content")
        return jsonify({"generated_text": generated_text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Note: In a production environment, debug=True should not be used.
    app.run(debug=True)
