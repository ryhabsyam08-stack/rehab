from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "أهلا بيكي في موقعي"

if __name__ == "__main__":
    app.run(debug=True)





