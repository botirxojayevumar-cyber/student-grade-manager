from flask import Flask, request, render_template
import grades

app = Flask(__name__)

students = {}

@app.route('/add_student', methods=['POST'])
def add_student():
    student_id = request.form['student_id']
    name = request.form['name']
    grades = request.form.getlist('grades')
    if not grades:
        grades = []
    for grade in grades:
        if not grades.is_valid_grade(grade):
            return render_template('index.html', students=students, error="Invalid grade")
    students[student_id] = {
        'name': name,
        'grades': grades
    }
    return render_template('index.html', students=students)

@app.route('/delete_student', methods=['POST'])
def delete_student():
    student_id = request.form['student_id']
    if student_id in students:
        del students[student_id]
    return render_template('index.html', students=students)

@app.route('/calculate_average', methods=['POST'])
def calculate_average():
    student_id = request.form['student_id']
    if student_id in students:
        average = grades.calculate_average(students[student_id]['grades'])
        return render_template('index.html', students=students, average=average)
    return render_template('index.html', students=students)

@app.route('/get_highest_grade', methods=['POST'])
def get_highest_grade():
    student_id = request.form['student_id']
    if student_id in students:
        highest_grade = grades.get_highest_grade(students[student_id]['grades'])
        return render_template('index.html', students=students, highest_grade=highest_grade)
    return render_template('index.html', students=students)

@app.route('/get_status', methods=['POST'])
def get_status():
    student_id = request.form['student_id']
    if student_id in students:
        status = grades.get_status(students[student_id]['grades'])
        return render_template('index.html', students=students, status=status)
    return render_template('index.html', students=students)

@app.route('/')
def index():
    return render_template('index.html', students=students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
