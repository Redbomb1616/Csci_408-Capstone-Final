from flask import Flask, render_template, redirect, url_for, flash, request
from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length
from markupsafe import escape
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY", "default-key-change-me")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///petrolhead.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Initializes CSRF protection and database
csrf = CSRFProtect(app)
db = SQLAlchemy(app)

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f"<Feedback {self.name}>"

class FeedbackForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=50)])
    message = TextAreaField('Message', validators=[DataRequired(), Length(max=500)])
    submit = SubmitField('Submit')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    form = FeedbackForm()

    if form.validate_on_submit():
        name = escape(form.name.data)
        message = escape(form.message.data)

        new_entry = Feedback(name=name, message=message)
        db.session.add(new_entry)
        db.session.commit()

        return redirect(url_for("feedback"))

    feedback_list = Feedback.query.all()
    return render_template("feedback.html", form=form, feedback_list=feedback_list)

import os

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=5000, debug=debug_mode)
