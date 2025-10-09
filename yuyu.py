from flask import Flask, render_template

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('base.html')


@app.route('/animales')
def animales():
    return render_template('animales.html')

if __name__  == "__main__":
    app.run(debug=True)