# Automated Morning Bot ☀️

A Python automation project that fetches a daily motivational quote from the ZenQuotes API and sends it automatically via Gmail SMTP.


## Features

* Email automation using Python
* API integration
* Secure environment variables
* SMTP email delivery
* Ready for scheduling with Task Scheduler or Cron

## Technologies Used

* Python
* Requests
* SMTP
* dotenv

## Installation

```bash
pip install -r requirements.txt
```

## Setup

Create a `.env` file:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
RECEIVER_EMAIL=receiver@gmail.com
```

Run:

```bash
python bot.py
```

## Future Improvements

* Multiple recipients
* HTML email templates
* Daily weather reports
* Task scheduling
* Logging system
