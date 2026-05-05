from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    message = db.Column(db.String(500), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ---------------- USER PAGE (UPDATED) ----------------
@app.route('/')
def home():
    total = Feedback.query.count()

    avg_rating = db.session.query(db.func.avg(Feedback.rating)).scalar()
    avg_rating = round(avg_rating, 1) if avg_rating else 0

    return render_template('index.html',
                           total=total,
                           avg_rating=avg_rating)

# ---------------- SUBMIT ----------------
@app.route('/submit', methods=['POST'])
def submit():
    fb = Feedback(
        name=request.form['name'],
        message=request.form['message'],
        rating=int(request.form['rating'])
    )
    db.session.add(fb)
    db.session.commit()
    return redirect('/')

# ---------------- ADMIN PAGE ----------------
@app.route('/admin')
def admin():
    feedbacks = Feedback.query.order_by(Feedback.created_at.desc()).all()

    total = Feedback.query.count()
    avg_rating = db.session.query(db.func.avg(Feedback.rating)).scalar()
    avg_rating = round(avg_rating, 1) if avg_rating else 0

    return render_template('admin.html',
                           feedbacks=feedbacks,
                           total=total,
                           avg_rating=avg_rating)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5000, debug=True)