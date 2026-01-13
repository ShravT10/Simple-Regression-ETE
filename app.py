from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('landing.html')

@app.route('/predict', methods=['GET','POST'])
def predict():
    if request.method == 'POST':
        

if __name__ == '__main__':
    app.run(debug=True)
