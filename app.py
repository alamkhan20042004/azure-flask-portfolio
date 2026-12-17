from flask import Flask, render_template

app = Flask(__name__)

VERSION = "2.0"
MESSAGE = "Successfully Updated Through Automated CI/CD Pipeline!"

@app.route('/')
def home():
    return render_template('index.html', version=VERSION, message=MESSAGE)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
