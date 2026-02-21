import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from src.config.settings import settings

def sendVerificationEmail(email: str, otp: str) -> bool:
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = "KATAMOVE - Email Verification Code"
        msg["From"] = settings.MAIL_USERNAME
        msg["To"] = email

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f5f5f5; }}
                .container {{ max-width: 600px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                .header {{ text-align: center; margin-bottom: 30px; }}
                .logo {{ font-size: 24px; font-weight: bold; color: #333; margin-bottom: 10px; }}
                .otp-container {{ background-color: #f8f9fa; padding: 20px; border-radius: 8px; text-align: center; margin: 20px 0; }}
                .otp-code {{ font-size: 32px; font-weight: bold; color: #007bff; letter-spacing: 5px; margin: 10px 0; }}
                .footer {{ margin-top: 30px; padding-top: 20px; border-top: 1px solid #eee; font-size: 12px; color: #666; text-align: center; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">KATAMOVE</div>
                    <h2>Email Verification Required</h2>
                </div>

                <p>Hello!</p>
                <p>Thank you for registering with KATAMOVE. 
                To complete your registration, please verify your email address using the OTP code below:</p>

                <div class="otp-container">
                    <p>Your verification code is:</p>
                    <div class="otp-code">{otp}</div>
                    <p><small>This code will expire in 5 minutes</small></p>
                </div>

                <p>If you didn't create an account with KATAMOVE, please ignore this email.</p>

                <div class="footer">
                    <p>Best regards,<br>KATAMOVE Team</p>
                    <p>This is an automated message, please do not reply to this email.</p>
                </div>
            </div>
        </body>
        </html>
        """

        text_content = f"""
        KATAMOVE - Email Verification

        Hello!

        Thank you for registering with KATAMOVE.
        Your verification code is: {otp}

        This code will expire in 5 minutes.

        If you didn't create an account, please ignore this email.

        Best regards,
        KATAMOVE Team
        """

        msg.attach(MIMEText(text_content, "plain"))
        msg.attach(MIMEText(html_content, "html"))

        server = smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT, timeout=30)
        server.starttls()
        server.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
        server.sendmail(settings.MAIL_USERNAME, email, msg.as_string())
        server.quit()

        return True

    except Exception as e:
        print(f"Failed to send email to {email}: {str(e)}")
        return False
    
