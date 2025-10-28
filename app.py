from flask import Flask, render_template

app = Flask(__name__)

# 1️⃣ /welcome - simple welcome message
@app.route('/welcome')
def welcome():
    return "<h2>🎉 Welcome to the Flask App!</h2>"

# 2️⃣ /hello/<username> - greets user by name using template
@app.route('/hello/<username>')
def hello_user(username):
    return render_template('hello.html', user=username)

# 3️⃣ /square/<int:number> - returns square of the number
@app.route('/square/<int:number>')
def square_number(number):
    result = number ** 2
    return f"<h3>The square of {number} is {result}</h3>"

# 4️⃣ /repeat/<string:word>/<int:times> - repeats the word
@app.route('/repeat/<string:word>/<int:times>')
def repeat_word(word, times):
    return f"<p>{(word + ' ') * times}</p>"

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)
