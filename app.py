from flask import Flask, render_template, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'
API = "https://api.spoonacular.com/recipes"
@app.route('/')
    return render_template('index.html')







if __name__ == '__main__':  
    app.run(debug=true)