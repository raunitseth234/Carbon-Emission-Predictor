# Carbon Emission Predictor

Carbon Emission Predictor is a machine learning-powered web application that estimates CO2 emissions from vehicles. It analyzes various vehicle parameters to predict carbon emissions, helping users understand their environmental impact.

## Features

- Machine learning model for accurate CO2 emission predictions
- Interactive web interface built with Flask
- Real-time predictions based on vehicle parameters
- Visual data representation

## Installation

1. Clone the repository:
```bash
git clone https://github.com/raunitseth234/Carbon-Emission-Predictor.git
cd Carbon-Emission-Predictor
```

2. Create and activate virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Set environment variables:
```bash
$env:PYTHONDONTWRITEBYTECODE=1;$env:FLASK_APP="app";$env:FLASK_ENV="development"
```

2. Run the Flask app:
```bash
python app.py
```

3. Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
Carbon-Emission-Predictor/
├── app.py                 # Main Flask application
├── model.pkl              # Trained ML model
├── vehicledata.csv        # Dataset
├── MLproject.ipynb        # Jupyter notebook for model training
├── requirements.txt       # Python dependencies
├── controllers/           # Application controllers
│   ├── __init__.py
│   └── websiterun.py     # Route handlers
├── static/               # Static assets (CSS, JS, images)
│   ├── styles.css
│   ├── slider.js
│   └── images/
└── templates/            # HTML templates
    └── home.html
```

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Matplotlib

## Contributing

Feel free to open issues or submit pull requests for improvements.

## License

This project is open source and available for educational purposes.
