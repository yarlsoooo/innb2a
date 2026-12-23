from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello World!"

@app.route("/hello/<string:name>")
def hello(name):
    return render_template("hello.html",name=name)

@app.route("/message/",methods=["GET","POST"])
def message():
    if request.method=="GET":
        return render_template("message.html")
    elif request.method =="POST":
        name=request.form.get("username")
        email=request.form.get("email")
        text=request.form.get("message")
        return render_template("message.html", name=name, email=email, message=text)
if __name__ == "__main__":
    app.run(debug=True, port=5000)


    