from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def home():
    return '<h1>Home Page</h1>'

@app.route('/angel')
def angel():
    return render_template('template.html')

if __name__ == '__main__':
    app.run(debug=True)