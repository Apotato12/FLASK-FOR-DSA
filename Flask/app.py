from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')



@app.route('/ToUppercase')
def ToUppercase():
    return render_template('ToUppercase.html')

@app.route('/AreaOfTriangle')
def AreaOfTriangle():
    return render_template('AreaOfTriangle.html')

@app.route('/AreaOfCircle')
def AreaOfCircle():
    return render_template('AreaOfCircle.html')

if __name__ == "__main__":
    app.run(debug=True)