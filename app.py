from flask import Flask, render_template, request, jsonify
import pickle

model = pickle.load(open('models/student_performance_model.pkl','rb'))
scalar = pickle.load(open('models/scaler.pkl','rb'))


app = Flask(__name__)

@app.route('/')
def home():
    return render_template('landing.html')

@app.route('/predict', methods=['GET','POST'])
def predict():
    if request.method == 'POST':
        hours_studied = float(request.form['hours_studied'])
        previous_score = float(request.form['previous_score'])
        sleep_hours = float(request.form['sleep_hours'])
        sample_papers = int(request.form['sample_papers'])
        
        data = scalar.transform([[hours_studied,previous_score,sleep_hours,sample_papers]])
        result = model.predict(data)

        return render_template('predict.html',score = result[0])
            
    return render_template('predict.html')  

if __name__ == '__main__':
    app.run(debug=True)
