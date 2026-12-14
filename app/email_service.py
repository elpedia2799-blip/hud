import requests
from flask import current_app

RESEND_ENDPOINT = "https://api.resend.com/emails"

class EmailDeliveryError(RuntimeError):
    """Raised when the email provider rejects or cannot accept a message."""

def send_email(to, subject, html, text=None):
    """Send email through Resend HTTPS API (works on Render Free)."""
    api_key = current_app.config.get("RESEND_API_KEY")
    sender = current_app.config.get("MAIL_DEFAULT_SENDER")
    if not api_key:
        raise EmailDeliveryError("RESEND_API_KEY is not configured.")
    if not sender:
        raise EmailDeliveryError("MAIL_DEFAULT_SENDER is not configured.")
    payload = {"from": sender, "to": [to] if isinstance(to, str) else to,
               "subject": subject, "html": html}
    if text:
        payload["text"] = text
    try:
        response = requests.post(RESEND_ENDPOINT, headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }, json=payload, timeout=25)
    except requests.RequestException as exc:
        current_app.logger.exception("Could not connect to the email provider.")
        raise EmailDeliveryError("Could not connect to the email provider.") from exc
    if not response.ok:
        current_app.logger.error("Email provider rejected message (HTTP %s): %s",
                                  response.status_code, response.text[:1000])
        raise EmailDeliveryError(f"Email provider returned HTTP {response.status_code}.")
    result=response.json()
    current_app.logger.info("Email accepted by provider. Message ID: %s", result.get("id"))
    return result
