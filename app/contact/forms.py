from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class ContactForm(FlaskForm):
    name = StringField("Your name", validators=[DataRequired(), Length(max=140)])
    email = StringField("Email address", validators=[DataRequired(), Email(), Length(max=180)])
    subject = StringField("Subject", validators=[DataRequired(), Length(max=180)])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10, max=5000)])
    submit = SubmitField("Send message")
