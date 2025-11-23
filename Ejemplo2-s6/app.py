from flask import Flask, render_template,url_for, request

app = Flask(__name__)
@app.route('/')
def root():
    lista = ["ghami","Natham","Elekctra"]
    return render_template("index.html" , lista= lista )

@app.route('/about')
def about():
    return render_template("about.html" )
@app.route('/submit', methods=['POST']) 
def submit(): 
    nombre = request.form.get('nombre') 
    email = request.form.get('email')

    return render_template('result.html', nombre=nombre, email=email) 

if __name__=='__main__':
    app.run(debug=True)