from flask import Flask, render_template, request, redirect, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# DB
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Model
class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    message = db.Column(db.String(500), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# HOME
@app.route('/')
def home():
    feedbacks = Feedback.query.order_by(Feedback.created_at.desc()).all()
    total = Feedback.query.count()

    avg_rating = db.session.query(db.func.avg(Feedback.rating)).scalar()
    avg_rating = round(avg_rating, 1) if avg_rating else 0

    return render_template(
        'index.html',
        feedbacks=feedbacks,
        total=total,
        avg_rating=avg_rating
    )

# SUBMIT FEEDBACK (FIXED - NO "already submitted" bug)
@app.route('/submit', methods=['POST'])
def submit():
    try:
        name = request.form.get('name')
        message = request.form.get('message')
        rating = request.form.get('rating')

        if not name or not message or not rating:
            return redirect('/')

        fb = Feedback(
            name=name,
            message=message,
            rating=int(rating)
        )

        db.session.add(fb)
        db.session.commit()

        return redirect('/')

    except Exception as e:
        return str(e)

# OPTIONAL API (for future upgrades)
@app.route('/api/feedbacks')
def api_feedbacks():
    data = Feedback.query.all()
    return jsonify([
        {
            "name": f.name,
            "message": f.message,
            "rating": f.rating,
            "time": str(f.created_at)
        } for f in data
    ])

# RUN (IMPORTANT FOR DOCKER)
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5000, debug=True)