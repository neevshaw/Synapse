# Synapse

Synapse is an AI-powered platform that matches high school & college students with small businesses that need digital solutions. Businesses post their technology needs, ranging from websites to AI-based marketing systems. Students complete these projects under the guidance of experienced mentors and gain practical experiences that enrich their portfolios, while businesses receive affordable support to thrive in a competitive market.

- **Demo video:**

<a href="https://www.youtube.com/watch?v=3xPCN-udqB8" target="_blank"><img src="https://img.youtube.com/vi/3xPCN-udqB8/0.jpg" alt="Thumbnail"></a>

## Features

- **Student and business accounts.** Sign up, log in, and keep a profile.
- **Learning path.** A map of 10 units covering topics like chatbots, Flutter, Python data analysis, APIs, HTML/CSS/JS, e-commerce, and cloud services.
- **Project board.** Businesses post projects with a deadline and description, and can mark them as fulfilled. Students browse projects and apply from the project page.
- **Application emails.** When a student applies, the app sends the business an email with the application through an AWS Lambda function.
- **AI student suggestions.** When posting a project, a business can ask for suggestions of which students fit it best, using Google Gemini.

## Tools Used

- Python / Flask, Flask-SQLAlchemy
- MySQL hosted on PythonAnywhere
- AWS Lambda + Gmail SMTP for outgoing emails
- Google Gemini for project/student matching
- HTML/CSS templates (Jinja2)
