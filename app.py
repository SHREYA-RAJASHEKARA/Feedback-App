from flask import Flask, render_template, request, redirect
import datetime

app = Flask(__name__)

DATA_FILE = "data.txt"


# 🏠 Home
@app.route('/')
def home():
    return render_template("index.html")


# 📩 Submit
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    feedback = request.form['feedback']
    rating = request.form['rating']
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    with open(DATA_FILE, "a") as f:
        f.write(f"{name}|{feedback}|{rating}|{time}\n")

    return redirect('/')


# 📊 Admin (View feedback)
@app.route('/admin')
def admin():
    feedback_list = []

    try:
        with open(DATA_FILE, "r") as f:
            for line in f.readlines():
                parts = line.strip().split("|")
                if len(parts) >= 4:
                    feedback_list.append({
                        "name": parts[0],
                        "feedback": parts[1],
                        "rating": parts[2],
                        "time": parts[3]
                    })
    except:
        pass

    return render_template("admin.html", feedback_list=feedback_list)


# 🚀 Run
if __name__ == '__main__':
    app.run(debug=True)