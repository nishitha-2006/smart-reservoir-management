from flask import Flask, render_template, request, jsonify
import random
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

reservoirs = [
    {"name": "Nagarjuna Sagar", "lat": 16.575, "lon": 79.312},
    {"name": "Srisailam", "lat": 16.072, "lon": 78.868}
]

X = np.array([
    [100000, 20000, 150],
    [150000, 25000, 180],
    [200000, 30000, 210]
])

y = np.array([60, 70, 80])

model = LinearRegression()
model.fit(X, y)

@app.route("/")
def home():
    return render_template("pro.html")

@app.route("/live_data")
def live_data():

    data = {
        "temperature": random.randint(20,40),
        "soil": random.randint(30,80),
        "water": random.randint(40,100)
    }

    return jsonify(data)

@app.route("/get_reservoirs")
def get_reservoirs():
    return jsonify(reservoirs)

@app.route("/add_reservoir", methods=["POST"])
def add_reservoir():

    data = request.json
    reservoirs.append(data)

    return jsonify({"status":"added"})

@app.route("/remove_reservoir", methods=["POST"])
def remove_reservoir():

    name = request.json["name"]

    global reservoirs
    reservoirs = [r for r in reservoirs if r["name"] != name]

    return jsonify({"status":"removed"})

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    population = int(data["population"])
    area = int(data["area"])
    rainfall = int(data["rainfall"])

    result = model.predict([[population, area, rainfall]])

    return jsonify({"prediction": float(result[0])})

@app.route("/forecast")
def forecast():

    forecast = [random.randint(50,100) for i in range(12)]

    return jsonify({"forecast": forecast})

@app.route("/rl")
def rl():

    action = random.choice(["Increase Release","Decrease Release","Maintain"])

    return jsonify({"action":action})

if __name__ == "__main__":
    app.run(debug=True)