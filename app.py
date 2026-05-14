from flask import Flask, request, jsonify, render_template
import csv
import os

app = Flask(__name__)

# File path for students.csv
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "students.csv")

# Store currently logged-in student
curr_stud = None


# Find student from CSV
def find_student(roll):
    try:
        with open(CSV_PATH, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            for row in reader:
                if row['roll_no'].lower() == roll.lower():
                    return row

    except FileNotFoundError:
        return None

    return None


# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Login route
@app.route('/login', methods=['POST'])
def login():
    global curr_stud

    data = request.get_json()
    roll = data['roll_no']

    student = find_student(roll)

    if student is not None:
        curr_stud = student
        return jsonify({
            "status": "success",
            "name": student['name']
        })

    return jsonify({"status": "fail"})


# Chatbot route
@app.route('/get', methods=['POST'])
def chatbot():
    global curr_stud

    if curr_stud is None:
        return jsonify({
            "reply": "Please login first with your roll number!"
        })

    msg = request.json['message'].lower()
    reply = ""

    # FEES
    if any(word in msg for word in ["fees", "fee", "payment", "money"]):
        reply = (
            f"💳 Course: {curr_stud['course']}\n"
            f"Semester Fees: Rs. {curr_stud['fees']}"
        )

    # EXAM
    elif any(word in msg for word in ["exam", "schedule", "test", "insem", "end sem", "practical"]):
        reply = (
            "📝 Exam Schedule\n\n"
            f"1st Insem: {curr_stud['insem1']}\n"
            f"2nd Insem: {curr_stud['insem2']}\n"
            f"Practical: {curr_stud['practical']}\n"
            f"End Sem: {curr_stud['endsem']}"
        )

    # SYLLABUS
    elif any(word in msg for word in ["syllabus", "subject", "subjects", "course"]):
        reply = (
            "📚 Your Subjects:\n"
            f"{curr_stud['syllabus']}"
        )

    # ADMISSION DETAILS
    elif any(word in msg for word in ["admission", "details", "profile", "student info"]):
        reply = (
            "🎓 Admission Details\n\n"
            f"Name: {curr_stud['name']}\n"
            f"Roll No: {curr_stud['roll_no']}\n"
            f"Course: {curr_stud['course']}\n"
            f"Admission Date: {curr_stud['admission_date']}\n"
            f"Contact: {curr_stud['contact']}\n"
            f"Email: {curr_stud['email']}"
        )

    # CONTACT
    elif any(word in msg for word in ["contact", "phone", "number", "mobile"]):
        reply = f"📞 Contact Number: {curr_stud['contact']}"

    # EMAIL
    elif any(word in msg for word in ["email", "mail"]):
        reply = f"📧 Email: {curr_stud['email']}"

    # NAME
    elif any(word in msg for word in ["name", "who am i"]):
        reply = f"Your name is {curr_stud['name']}"

    # GREETING
    elif any(word in msg for word in ["hi", "hello", "hey"]):
        reply = f"Hello {curr_stud['name']}! How can I help you today?"

    else:
        reply = (
            "Sorry, I didn't understand that.\n\n"
            "Try asking:\n"
            "• What is my fees?\n"
            "• Show exam schedule\n"
            "• Tell my contact number\n"
            "• Show admission details"
        )

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)