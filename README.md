# User Profile Card Generator

A simple and responsive web application that allows users to create a personalized profile card by entering their name, bio, and profile image URL.

This project is developed as part of a Full Stack Development internship using Python Flask, HTML, and CSS.

## Features

- Create a personalized user profile card.
- Enter your name and a short bio.
- Add a profile picture using an image URL.
- Preview the generated profile card.
- Validate user inputs before generating the card.
- Responsive design for desktop and mobile devices.
- Create another profile using the reset option.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Page structure |
| CSS | Styling and responsive design |

## Project Structure

```text
UserProfileCard/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── default-avatar.svg
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/divith180308-vsb/UserProfileCard-Generator.git
```

### 2. Open the project folder

```bash
cd UserProfileCard-Generator
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open the application

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

## How to Use

1. Enter your full name.
2. Write a short bio about yourself.
3. Enter a profile image URL (optional).
4. Click **Generate Profile Card**.
5. View your generated profile card.
6. Click **Create Another Profile** to generate a new card.

## Application Workflow

```text
User Input
    ↓
HTML Form
    ↓
Flask Backend
    ↓
Input Validation
    ↓
Profile Card Generation
    ↓
Display Profile Preview
```

## Learning Outcomes

- Understanding Flask routes and HTTP POST requests.
- Handling form data using Python.
- Rendering dynamic HTML using Jinja templates.
- Connecting frontend forms with a Python backend.
- Creating responsive user interfaces using CSS.
- Implementing basic input validation.

## Future Improvements

- Save profile cards in a database.
- Add image upload functionality.
- Allow users to download profile cards.
- Add more profile card themes and customization options.

## Author

**Divith**

Computer Science and Engineering Student

Full Stack Development Intern

---

**GitHub Repository:** [UserProfileCard-Generator](https://github.com/divith180308-vsb/UserProfileCard-Generator)

