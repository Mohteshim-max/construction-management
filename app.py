from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Construction Management System Running"

@app.route('/projects')
def projects():
    return "Projects Module"

@app.route('/materials')
def materials():
    return "Materials Module"

@app.route('/labour')
def labour():
    return "Labour Module"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
