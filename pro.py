from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import random
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

app = Flask(__name__)
CORS(app)



@app.route("/data")
def data():

    temperature = round(random.uniform(25,35),2)
    moisture = round(random.uniform(40,80),2)
    water_level = round(random.uniform(30,100),2)

    return jsonify({
        "temperature":temperature,
        "moisture":moisture,
        "water_level":water_level
    })




def build_lstm():

    model = Sequential([
        LSTM(32, input_shape=(3,1)),
        Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse')

    return model


lstm_model = build_lstm()

X_train = np.array([
[[8],[20000],[700]],
[[9],[22000],[750]],
[[10],[25000],[800]],
[[11],[27000],[820]],
[[12],[30000],[850]]
])

y_train = np.array([120,135,150,165,180])

lstm_model.fit(X_train,y_train,epochs=200,verbose=0)




class ReservoirAgent:

    def __init__(self):
        self.actions=[5,10,20]

    def decide(self,storage):

        if storage>250:
            return self.actions[2]

        elif storage>180:
            return self.actions[1]

        else:
            return self.actions[0]


agent = ReservoirAgent()




@app.route("/analyze",methods=["POST"])
def analyze():

    data=request.json

    population=float(data["population"])
    irrigation=float(data["irrigation"])
    rainfall=float(data["rainfall"])
    storage=float(data["storage"])

    X_input=np.array([[[population],[irrigation],[rainfall]]])

    forecast_demand=float(lstm_model.predict(X_input,verbose=0)[0][0])

    rl_release=agent.decide(storage)

    updated_storage=storage-rl_release

    evap_loss=0.08*updated_storage
    risk_buffer=0.15*updated_storage

    easc=updated_storage-(forecast_demand+evap_loss+risk_buffer)

   
    available=max(updated_storage-forecast_demand,0)

    drinking=available*0.30
    agriculture=available*0.50
    industry=available*0.20

    status="Stable System" if easc>0 else "Adaptive Control Needed"

    return jsonify({

        "forecast_demand":round(forecast_demand,2),
        "rl_release":rl_release,
        "updated_storage":round(updated_storage,2),
        "easc":round(easc,2),

        "drinking":round(drinking,2),
        "agriculture":round(agriculture,2),
        "industry":round(industry,2),

        "status":status

    })




@app.route("/")
def home():
    return render_template("pro.html")


if __name__=="__main__":
    app.run(debug=True)