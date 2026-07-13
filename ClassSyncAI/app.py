from flask import Flask, render_template

app = Flask(__name__)

# Login Page
@app.route('/')
def login():
    return render_template('login.html')

# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# Faculty Management
@app.route('/faculty')
def faculty():
    return render_template('faculty.html')

# Classroom Allocation
@app.route('/classroom')
def classroom():
    return render_template('classroom.html')

# Timetable Scheduler
@app.route('/timetable')
def timetable():
    return render_template('timetable.html')

# Attendance Management
@app.route('/attendance')
def attendance():
    return render_template('attendance.html')

# Notification Service
@app.route('/notification')
def notification():
    return render_template('notification.html')

# Run Application
if __name__ == '__main__':
    app.run(debug=True)