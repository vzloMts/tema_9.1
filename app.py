from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/api/time')
def get_time():
    return jsonify({'time': datetime.now().strftime('%H:%M:%S')})

@app.route('/api/echo', methods=['POST'])
def echo():
    data = request.get_json()
    return jsonify({'msg': data['msg']})

@app.route('/')
def index():
    name = request.args.get('name', 'Гость')
    return render_template('index.html', name=name)

@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        msg = request.form.get('message')
        return render_template('result.html', message=msg)
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True)
