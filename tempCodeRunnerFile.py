from flask import Flask, request, render_template
import spacy

nlp = spacy.load("en_core_web_sm")

app = Flask(__name__)

POS_TEXT_COLORS = {
    "NOUN": "color:#0984e3;",
    "PROPN": "color:#6c5ce7;",
    "PRON": "color:#00cec9;",
    "VERB": "color:#00b894;",
    "ADJ": "color:#fdcb6e;",
    "ADV": "color:#e84393;",
    "ADP": "color:#6d4c41;",
    "DET": "color:#636e72;",
    "CCONJ": "color:#d63031;",
    "INTJ": "color:#fd79a8;",
    "PUNCT": "color:#2d3436;",
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    text = ""
    if 'file' in request.files and request.files['file'].filename != '':
        text = request.files['file'].read().decode('utf-8', errors='ignore')
    elif 'user_text' in request.form and request.form['user_text'].strip() != '':
        text = request.form['user_text']
    if not text.strip():
        return render_template('index.html', error="Please upload a file or enter text before continuing.")

    doc = nlp(text)
    highlighted_text = ""
    for token in doc:
        style = POS_TEXT_COLORS.get(token.pos_, "color:black;")
        highlighted_text += f'<span style="{style}" data-pos="{token.pos_}">{token.text}</span> '

    return render_template('result.html', text=text, html=highlighted_text)

if __name__ == "__main__":
    app.run(debug=True)
