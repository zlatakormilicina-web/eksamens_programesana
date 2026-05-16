from flask import Flask, render_template

app = Flask(__name__, template_folder='skati')

# 1. skats
@app.route('/')
def sakumlapa():
    return render_template('eksamens_programesana.html')


# 2. skats
@app.route('/parmums')
def parmums():
    return render_template('parmums.html')


# 3. skats ar mainīgo
@app.route('/eksperiments/<nosaukums>')
def eksperiments(nosaukums):
    return render_template('eksperiments.html', nosaukums=nosaukums)


# 4. skats ar mainīgo
@app.route('/zinatnieks/<vards>')
def zinatnieks(vards):
    return render_template('zinatnieks.html', vards=vards)


# 5. skats ar mainīgo
@app.route('/formula/<int:id>')
def formula(id):
    return render_template('formula.html', id=id)

if __name__ == '__main__':
    app.run(debug=True)