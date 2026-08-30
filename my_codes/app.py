from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Sample Data Store (Database-kku badhilaa simple list)
students = [
    {"id": 1, "name": "Ramesh", "roll": "101", "course": "Python"},
    {"id": 2, "name": "Priya", "roll": "102", "course": "Java"}
]

@app.route('/')
def home():
    return render_template('index.html')

# Get all students
@app.route('/api/students', methods=['GET'])
def get_students():
    return jsonify(students)

# Add new student
@app.route('/api/students', methods=['POST'])
def add_student():
    data = request.json
    new_student = {
        "id": len(students) + 1,
        "name": data['name'],
        "roll": data['roll'],
        "course": data['course']
    }
    students.append(new_student)
    return jsonify({"message": "Student added successfully!", "student": new_student})

if __name__ == '__main__':
    app.run(debug=True)