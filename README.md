# Real-Time Sentiment Analyzer

A modern, lightweight web application that performs real-time sentiment analysis on text input. Built with **Flask**, **PyTorch**, and the **Hugging Face Transformers** library.

## 🚀 Features

- **Real-Time Analysis**: Get instant feedback as you type (with optimized debouncing).
- **Accurate Predictions**: Utilizes the `distilbert-base-uncased-finetuned-sst-2-english` model for high-accuracy sentiment classification.
- **Confidence Scores**: Displays the model's confidence percentage for each prediction.
- **Modern UI**: A clean, responsive, and user-friendly interface.
- **Color-Coded Feedback**: Visual indicators for Positive (Green) and Negative (Red) sentiments.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: PyTorch, Transformers (Hugging Face)
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API)

## 📋 Installation

### Prerequisites
- Python 3.8 or higher
- `pip` (Python package installer)

### Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/rtsa.git
   cd rtsa
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃 Usage

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Access the application**:
   Open your web browser and navigate to `http://127.0.0.1:5000`.

3. **Analyze Sentiment**:
   Type any sentence in the text area and watch the sentiment label and confidence score update in real-time.

## 📂 Project Structure

```
RTSA/
├── app.py                # Flask application entry point
├── emotion_model.py      # Sentiment analysis logic & model loading
├── requirements.txt      # Project dependencies
├── static/
│   └── style.css         # UI styling
├── templates/
│   └── index.html        # Frontend layout
└── README.md             # Project documentation
```

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---
*Created for the Real-Time Sentiment Analysis (RTSA) Project.*
