# Smart Reservoir Management System

A Flask-based web application for intelligent water resource management and reservoir optimization using AI/ML.

## Features

- **Live Reservoir Monitoring**: Real-time display of temperature, soil moisture, and water levels
- **AI Water Analysis**: LSTM neural network for demand forecasting
- **Reinforcement Learning**: Intelligent water release decisions
- **Interactive Dashboard**: Visual representation with Chart.js
- **Geolocation Mapping**: Reservoir locations across India using Leaflet
- **Water Allocation System**: Optimal distribution for drinking, agriculture, and industry

## Project Structure

```
capstone finn/
├── pro.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
└── static/
    └── pro.css           # Stylesheet
└── templates/
    └── pro.html          # Frontend HTML
```

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd capstone\ finn
```

2. **Create a virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
   
   - **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   - **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Start the Application

```bash
python pro.py
```

The application will run on `http://localhost:5000`

### Dashboard Features

1. **Dashboard Tab**
   - View real-time sensor data (Temperature, Moisture, Water Level)
   - Interactive chart showing water level trends

2. **Reservoir Location Tab**
   - Interactive map showing major reservoirs across India
   - Click on markers for reservoir names

3. **AI Water Analysis Tab**
   - Input parameters:
     - Population (in lakhs)
     - Irrigated Area (hectares)
     - Current Storage (Mm³)
     - Rainfall (mm)
   - View AI-generated insights:
     - LSTM demand forecasting
     - RL-based release decisions
     - Water allocation percentages
     - System status

## Technologies Used

- **Backend**: Flask, Flask-CORS
- **Machine Learning**: TensorFlow, Keras, NumPy
- **Frontend**: HTML5, CSS3, JavaScript
- **Visualization**: Chart.js, Leaflet.js
- **API**: RESTful API with JSON

## API Endpoints

### GET `/`
Returns the main dashboard HTML page

### GET `/data`
Returns current sensor data
```json
{
  "temperature": 30.45,
  "moisture": 65.23,
  "water_level": 78.90
}
```

### POST `/analyze`
Analyzes water demand and allocation
- **Request Body**:
```json
{
  "population": 10,
  "irrigation": 25000,
  "storage": 200,
  "rainfall": 850
}
```

- **Response**:
```json
{
  "forecast_demand": 120.5,
  "rl_release": 20,
  "updated_storage": 180.5,
  "easc": 50.23,
  "drinking": 25.5,
  "agriculture": 42.5,
  "industry": 17.0,
  "status": "Stable System"
}
```

## System Architecture

### LSTM Neural Network
- Predicts water demand based on population, irrigation, and rainfall
- Trained on historical water consumption patterns
- Input shape: (3, 1) - three parameters as time series

### Reinforcement Learning Agent
- Makes intelligent decisions on water release volumes
- Considers current storage levels
- Release actions: 5, 10, 20 Mm³

### Water Allocation Strategy
- Drinking: 30% of available water
- Agriculture: 50% of available water
- Industry: 20% of available water

## Key Metrics

- **EASC (Effective Adaptive Storage Capacity)**: Indicates buffer after accounting for evaporation and risk

## Future Enhancements

- [ ] Historical data analysis and storage
- [ ] Multiple reservoir cascade modeling
- [ ] IoT sensor integration
- [ ] Real-time rainfall data integration
- [ ] Advanced ML models (GRU, Transformer)
- [ ] User authentication and roles
- [ ] Database integration
- [ ] Automated alerts and notifications

## License

This project is open source and available under the MIT License.

## Author

Capstone Project - Smart Water Resource Management

## Support

For issues or questions, please create an issue in the repository.

---

**Note**: This is a demonstration system. For production use, integrate with real IoT sensors and databases.
