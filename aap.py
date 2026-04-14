from flask import Flask, request, jsonify, render_template
import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# STEP 1: Data create (dummy dataset)
data = {
    'hours': [1, 2, 3, 4, 5, 6, 7, 8],
    'sleep': [6, 7, 6, 8, 7, 8, 7, 9],
    'score': [40, 50, 55, 65, 70, 80, 85, 95]
}

df = pd.DataFrame(data)

# STEP 2: X & y
X = df[['hours', 'sleep']]
y = df['score']

# STEP 3: Model
model = LinearRegression()
model.fit(X, y)

# STEP 4: Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained & saved ✅")

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

# API (IMPORTANT)
from flask import Flask, request, jsonify, render_template
import sqlite3
import pickle

app = Flask(__name__)

# --- STEP 1: Database Initialization ---
def init_db():
    conn = sqlite3.connect('predictions.db') # Ye file ban jayegi
    c = conn.cursor()
    # Table banana agar pehle se nahi bana hai
    c.execute('''CREATE TABLE IF NOT EXISTS history 
                 (hours REAL, sleep REAL, score REAL)''')
    conn.commit()
    conn.close()

init_db() # App shuru hote hi DB ready ho jaye

model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    if not data or 'hours' not in data or 'sleep' not in data:
        return jsonify({'error': 'Bhai, data missing hai!'}), 400

    try:
        hours = float(data['hours'])
        sleep = float(data['sleep'])
        prediction = round(model.predict([[hours, sleep]])[0], 2)

        # --- STEP 2: Database mein save karna ---
        conn = sqlite3.connect('predictions.db')
        c = conn.cursor()
        c.execute("INSERT INTO history (hours, sleep, score) VALUES (?, ?, ?)", 
                  (hours, sleep, prediction))
        conn.commit()
        conn.close()
        # ---------------------------------------

        return jsonify({'score': prediction})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
   # Server start hone se pehle history dikhane ke liye
    print("--- Checking Database History ---")
    try:
        conn = sqlite3.connect('predictions.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM history")
        rows = cursor.fetchall()
        for row in rows:
            print(row)
        conn.close()
    except:
        print("Database abhi khali hai!")

    app.run(debug=True)
    app.run(debug=True)