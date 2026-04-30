# app.py
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    """Render the main portfolio page."""
    return render_template('index.html')

@app.route('/api/profile')
def profile():
    """Return profile data as JSON for dynamic updates."""
    profile_data = {
        "name": "P. Sailaja",
        "email": "ponnathotasailaja014@gmail.com",
        "phone": "9866292221",
        "summary": "I am passionate about learning and writing, with a strong interest in participating in various activities. I am eager to enhance my skills and contribute effectively in a professional environment.",
        "education": [
            {"degree": "B.Tech", "status": "Present", "institution": "Vivekananda Junior College"},
            {"degree": "Intermediate", "percentage": "77%", "year": "2024", "institution": "Vivekananda Junior College"},
            {"degree": "10th Grade", "percentage": "80%", "year": "2022", "institution": "Johns High School"}
        ],
        "skills": ["Prompt Engineering", "C Programming", "Data Structures"],
        "projects": ["Portfolio Project"],
        "certificates": ["Quiz Participation Certificate", "JAM (Just A Minute) Certificate"],
        "soft_skills": ["Communication Skills"],
        "hobbies": ["Reading Books", "Engaging in productive activities during free time"]
    }
    return jsonify(profile_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)