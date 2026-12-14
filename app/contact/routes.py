from html import escape

from flask import render_template, redirect, url_for, flash, current_app
from ..extensions import db
from ..models import ContactMessage
from ..email_service import send_email, EmailDeliveryError
from . import contact_bp
from .forms import ContactForm

@contact_bp.route("/contact", methods=["GET", "POST"])
def index():
    form = ContactForm()
    if form.validate_on_submit():
        name = form.name.data.strip()
        email = form.email.data.strip().lower()
        subject = form.subject.data.strip()
        message_text = form.message.data.strip()
        message = ContactMessage(name=name, email=email, subject=subject, message=message_text)
        db.session.add(message)
        db.session.commit()

        # Notify the organisation; the contact message is saved even if email fails.
        try:
            destination = current_app.config.get("SITE_EMAIL")
            if destination:
                send_email(
                    destination,
                    f"HUDÀ website contact: {subject}",
                    f"<h2>New contact message</h2><p><b>From:</b> {escape(name)} ({escape(email)})</p>"
                    f"<p><b>Subject:</b> {escape(subject)}</p><p>{escape(message_text).replace(chr(10), '<br>')}</p>",
                    f"From: {name} ({email})\nSubject: {subject}\n\n{message_text}",
                )
        except EmailDeliveryError:
            current_app.logger.exception("Contact notification email failed.")

        flash("Thank you. Your message has been received.", "success")
        return redirect(url_for("contact.index"))
    return render_template("contact/index.html", form=form)
