from flask import Flask

app = Flask(__name__)

try:
   from controllers.websiterun import init_routes
   init_routes(app)
except Exception as e:
    print(e)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# $env:PYTHONDONTWRITEBYTECODE=1;$env:FLASK_APP="app";$env:FLASK_ENV = "development"