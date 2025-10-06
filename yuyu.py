from flask import Flask, render_template

app=Flask(__name__)

@app.route('/')
def home():
    arr=["Luis", "paco", "Maria", "Alvarez"]
    autor = " Menis pan"
    vista = "-_-"
    return render_template('index.html',nombre = autor, amigos = arr)


if __name__  == "__main__":
    app.run(debug=True)