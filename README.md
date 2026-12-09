# Synapse

Synapse connects students who are learning tech skills with local businesses that need small tech projects done. Students work through short lessons (AI, app development, data analysis, web development, cloud, automation, and more), then apply to real projects that businesses post on the platform.

- **Website:** https://www.myquesttech.com/
- **Demo video:** https://youtu.be/3xPCN-udqB8

## Features

- **Student and business accounts.** Sign up, log in, and keep a profile (interests and location for students; industry, contact, and description for businesses).
- **Learning path.** A map of 10 units covering topics like chatbots, Flutter, Python data analysis, APIs, HTML/CSS/JS, e-commerce, and cloud services. Unit 1 has lessons and a quiz.
- **Project board.** Businesses post projects with a deadline and description, and can mark them as fulfilled. Students browse projects and apply from the project page.
- **Application emails.** When a student applies, the app sends the business an email with the application through an AWS Lambda function.
- **AI student suggestions.** When posting a project, a business can ask for suggestions of which students fit it best, using Google Gemini.

## Tech stack

- Python / Flask, Flask-Login, Flask-SQLAlchemy
- MySQL (via PyMySQL), originally hosted on PythonAnywhere
- AWS Lambda + Gmail SMTP for outgoing email
- Google Gemini for project/student matching
- HTML/CSS templates (Jinja2)
