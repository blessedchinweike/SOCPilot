import smtplib

from email.message import EmailMessage

from app.core.config import settings


class Notifier:

    @staticmethod
    def email(subject, body):

        msg = EmailMessage()

        msg["Subject"] = subject

        msg["From"] = settings.SMTP_USER

        msg["To"] = settings.ALERT_EMAIL

        msg.set_content(body)

        with smtplib.SMTP_SSL(

            settings.SMTP_SERVER,

            settings.SMTP_PORT,

        ) as smtp:

            smtp.login(

                settings.SMTP_USER,

                settings.SMTP_PASSWORD,

            )

            smtp.send_message(msg)