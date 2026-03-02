from django.core.signing import TimestampSigner

signer = TimestampSigner()

def generate_email_token(email):
    return signer.sign(email)

def verify_email_token(token, max_age=3600):
    try:
        email = signer.unsign(token, max_age=max_age)
        return email
    except Exception:
        return None

def generate_password_reset_token(email):
    return signer.sign(email)

def verify_password_reset_token(token, max_age=1800):  # 30 minutes
    try:
        email = signer.unsign(token, max_age=max_age)
        return email
    except Exception:
        return None