from flask import Flask, render_template, request, jsonify
from emotion_model import SentimentAnalyzer

app = Flask(__name__)

# Initialize the sentiment analyzer globally
# It will load the model once when the app starts
analyzer = SentimentAnalyzer()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Get the text input from the request
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({"error": "No text provided"}), 400
        
    try:
        # Perform sentiment prediction
        result = analyzer.predict(text)
        
        # Return the JSON response
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Run the Flask app on localhost (port 5000)
    # Debug mode is helpful for development
    app.run(debug=True, host='0.0.0.0', port=5000)
