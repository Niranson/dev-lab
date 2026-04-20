from flask import flask

app=Flask(__name__)

@app.run('/')
def greet():
    return "hello,from flask-app"

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000)