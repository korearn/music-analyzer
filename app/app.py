# app/app.py
from flask import Flask, jsonify, request
import json
from music_theory import analyze_chord_progression, find_similar_progressions, generate_chord_recommendations

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "service": "Music Theory Analyzer API",
        "version": "1.0",
        "endpoints": [
            "/analyze?chords=C,G,Am,F",
            "/similar?chords=C,G,Am,F", 
            "/recommend?chords=C,G,Am",
            "/web (interfaz web)"
        ]
    })

@app.route('/analyze')
def analyze():
    chords_param = request.args.get('chords', 'C,G,Am,F')
    chords = [chord.strip() for chord in chords_param.split(',')]
    
    analysis = analyze_chord_progression(chords)
    return jsonify(analysis)

@app.route('/similar')
def similar():
    chords_param = request.args.get('chords', 'C,G,Am,F')
    chords = [chord.strip() for chord in chords_param.split(',')]
    
    similar = find_similar_progressions(chords)
    return jsonify({
        'input_progression': chords,
        'similar_progressions': similar
    })

@app.route('/recommend')
def recommend():
    chords_param = request.args.get('chords', 'C,G,Am')
    chords = [chord.strip() for chord in chords_param.split(',')]
    
    recommendations = generate_chord_recommendations(chords)
    return jsonify({
        'current_progression': chords,
        'recommendations': recommendations
    })

@app.route('/web')
def web_interface():
    """Interfaz web simple"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Music Theory Analyzer</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 800px; margin: 0 auto; }
            input, button { padding: 10px; margin: 5px; }
            .result { background: #f5f5f5; padding: 15px; margin: 10px 0; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎵 Music Theory Analyzer</h1>
            
            <div>
                <h3>Analizar Progresión:</h3>
                <input type="text" id="chordsInput" value="C,G,Am,F" placeholder="Ej: C,G,Am,F">
                <button onclick="analyzeChords()">Analizar</button>
                <button onclick="findSimilar()">Buscar Similares</button>
                <button onclick="getRecommendations()">Recomendaciones</button>
            </div>
            
            <div id="result" class="result"></div>
        </div>

        <script>
            async function analyzeChords() {
                const chords = document.getElementById('chordsInput').value;
                const response = await fetch('/analyze?chords=' + chords);
                const data = await response.json();
                document.getElementById('result').innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            }
            
            async function findSimilar() {
                const chords = document.getElementById('chordsInput').value;
                const response = await fetch('/similar?chords=' + chords);
                const data = await response.json();
                document.getElementById('result').innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            }
            
            async function getRecommendations() {
                const chords = document.getElementById('chordsInput').value;
                const response = await fetch('/recommend?chords=' + chords);
                const data = await response.json();
                document.getElementById('result').innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            }
        </script>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)