from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Student(db.Model):
    __tablename__ = 'student'
    student_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    roll_number = db.Column(db.String, unique=True, nullable=False)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String)
    enrollments = db.relationship('Enrollment', backref='student', cascade='all, delete-orphan')

class Course(db.Model):
    __tablename__ = 'course'
    course_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    course_code = db.Column(db.String, unique=True, nullable=False)
    course_name = db.Column(db.String, nullable=False)
    course_description = db.Column(db.String)
    enrollments = db.relationship('Enrollment', backref='course', cascade='all, delete-orphan')

class Enrollment(db.Model):
    __tablename__ = 'enrollments'
    enrollment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    estudent_id = db.Column(db.Integer, db.ForeignKey('student.student_id'), nullable=False)
    ecourse_id = db.Column(db.Integer, db.ForeignKey('course.course_id'), nullable=False)

@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

@app.route('/student/create', methods=['GET', 'POST'])
def create_student():
    if request.method == 'GET':
        courses = Course.query.all()
        return render_template('create.html', courses=courses)
    
    if request.method == 'POST':
        roll = request.form.get('roll')
        f_name = request.form.get('f_name')
        l_name = request.form.get('l_name')
        selected_courses = request.form.getlist('courses')

        existing_student = Student.query.filter_by(roll_number=roll).first()
        if existing_student:
            return render_template('already_exists.html')
        
        new_student = Student(roll_number=roll, first_name=f_name, last_name=l_name)
        db.session.add(new_student)
        db.session.flush()

        for course_id in selected_courses:
            enrollment = Enrollment(estudent_id=new_student.student_id, ecourse_id=int(course_id))
            db.session.add(enrollment)
        
        db.session.commit()
        return redirect(url_for('index'))

@app.route('/student/<int:student_id>/update', methods=['GET', 'POST'])
def update_student(student_id):
    student = Student.query.get(student_id)
    
    if not student:
        return redirect(url_for('index'))
    
    if request.method == 'GET':
        courses = Course.query.all()
        enrolled_course_ids = [e.ecourse_id for e in student.enrollments]
        return render_template('update.html', student=student, courses=courses, enrolled_course_ids=enrolled_course_ids)
    
    if request.method == 'POST':
        f_name = request.form.get('f_name')
        l_name = request.form.get('l_name')
        selected_courses = request.form.getlist('courses')

        student.first_name = f_name
        student.last_name = l_name

        Enrollment.query.filter_by(estudent_id=student_id).delete()
        
        for course_id in selected_courses:
            enrollment = Enrollment(estudent_id=student_id, ecourse_id=int(course_id))
            db.session.add(enrollment)
        
        db.session.commit()
        return redirect(url_for('index'))

@app.route('/student/<int:student_id>/delete')
def delete_student(student_id):
    student = Student.query.get(student_id)
    if student:
        db.session.delete(student)
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/student/<int:student_id>')
def student_details(student_id):
    student = Student.query.get(student_id)
    if not student:
        return redirect(url_for('index'))
    
    enrollments = Enrollment.query.filter_by(estudent_id=student_id).all()
    enrolled_courses = []
    for enrollment in enrollments:
        course = Course.query.get(enrollment.ecourse_id)
        if course:
            enrolled_courses.append(course)
    return render_template('details.html', student=student, courses=enrolled_courses)

if __name__ == '__main__':
    app.run()