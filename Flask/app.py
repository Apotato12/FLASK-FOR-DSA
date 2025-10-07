from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ToUppercase', methods=['GET', 'POST'])
def ToUppercase():
    if request.method == 'POST':
        text = request.form.get('inputText', '').strip()
        upper = text.upper() if text else ''
        return render_template('ToUppercase.html', result=upper)
    return render_template('ToUppercase.html')


@app.route('/AreaOfTriangle', methods=['GET', 'POST'])
def AreaOfTriangle():
    if request.method == 'POST':
        base_str = request.form.get('base', '').strip()
        height_str = request.form.get('height', '').strip()
        try:
            base = float(base_str)
            height = float(height_str)
            if base < 0 or height < 0:
                raise ValueError("Base and height cannot be negative")
            area = 0.5 * base * height
            return render_template('AreaOfTriangle.html', result=f"{area:.2f}", base=base_str, height=height_str)
        except ValueError:
            return render_template('AreaOfTriangle.html', error="Please enter valid non-negative numbers for base and height.")
    return render_template('AreaOfTriangle.html')


@app.route('/AreaOfCircle', methods=['GET', 'POST'])
def AreaOfCircle():
    if request.method == 'POST':
        radius_str = request.form.get('radius', '').strip()
        try:
            radius = float(radius_str)
            if radius < 0:
                raise ValueError("Radius cannot be negative")
            area = math.pi * radius * radius
            return render_template('AreaOfCircle.html', result=f"{area:.2f}", radius=radius_str)
        except ValueError:
            return render_template('AreaOfCircle.html', error="Please enter a valid non-negative number for the radius.")
    return render_template('AreaOfCircle.html')


if __name__ == "__main__":
    app.run(debug=True)