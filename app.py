from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "Python Server is running on Render!"
