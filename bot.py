import os
import smtplib
import requests

from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables
load_dotenv()

SENDER_EMAIL = os.getenv("EMAIL_ADDRESS")
SENDER_PASSWORD = os.getenv("EMAIL_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")


def fetch_daily_quote():
    """
    Fetch a motivational quote.
    """

    try:
        response = requests.get(
            "https://zenquotes.io/api/random"
        )

        if response.status_code == 200:
            data = response.json()

            quote = data[0]["q"]
            author = data[0]["a"]

            return f'"{quote}"\n\n— {author}'

    except Exception as e:
        print("Quote Error:", e)

    return "Have a productive day!"


def send_email():

    quote = fetch_daily_quote()

    message = MIMEMultipart()

    message["From"] = SENDER_EMAIL
    message["To"] = RECEIVER_EMAIL
    message["Subject"] = "☀️ Good Morning! Daily Inspiration"

    body = f"""
Hello,

Here is your motivational quote for today:

{quote}

Have an amazing day!

Regards,
Mujtaba
"""

    message.attach(MIMEText(body, "plain"))

    try:

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            SENDER_EMAIL,
            SENDER_PASSWORD
        )

        server.sendmail(
            SENDER_EMAIL,
            RECEIVER_EMAIL,
            message.as_string()
        )

        server.quit()

        print("Email sent successfully!")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    send_email()