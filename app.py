from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/paginas/<pagina>')
def paginas(pagina):
    return render_template(f'paginas/{pagina}')

if __name__ == '__main__':
    app.run(debug=True)
