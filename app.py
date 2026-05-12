
from flask import Flask, render_template, request, redirect, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Length, Email, Regexp
from flask_bcrypt import Bcrypt
from forms import StudentForm

app = Flask(__name__)

# SECURITY CONFIG
app.config['SECRET_KEY'] = 'replace-with-a-strong-random-secret'  # set a secure random value in production
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///firstapp.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Session cookie hardening
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Initialize extensions
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
csrf = CSRFProtect(app)
csrf.init_app(app)

# Models
class Student(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(100), nullable=False)
    lastname = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

# Forms
class StudentForm(FlaskForm):
    firstname = StringField('First Name', validators=[DataRequired(), Length(min=1, max=50),
                        Regexp(r'^[A-Za-z\\s-]+$', message='Names must contain only letters, spaces or hyphens')])
    lastname = StringField('Last Name', validators=[DataRequired(), Length(min=1, max=50),
                        Regexp(r'^[A-Za-z\\s-]+$', message='Names must contain only letters, spaces or hyphens')])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    phone = StringField('Phone', validators=[DataRequired(), Regexp(r'^[0-9+\\-\\s]{7,20}$', message='Invalid phone')])
    submit = SubmitField('Submit')

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=8)])
    submit = SubmitField('Register')

# Routes
@app.before_request
def make_session_permanent():
    session.permanent = True

@app.route('/', methods=['GET', 'POST'])
def index():
    form = StudentForm()
    print("Form submitted?", form.is_submitted())         # 👈 Added
    print("Form validated?", form.validate_on_submit())   # 👈 Added
    print("Errors:", form.errors)                         # 👈 Added
    if form.validate_on_submit():
        # validated and sanitized data from form
        student = Student(firstname=form.firstname.data.strip(),
                          lastname=form.lastname.data.strip(),
                          email=form.email.data.strip(),
                          phone=form.phone.data.strip())
        db.session.add(student)
        db.session.commit()
        flash('Student added.', 'success')
        return redirect('/')
    allStudents = Student.query.all()
    return render_template('index.html', allStudents=allStudents, form=form)

@app.route('/delete/<int:sno>', methods=['POST'])
def delete(sno):
    # Use parameterized ORM query - safe from SQL injection
    student = Student.query.filter_by(sno=sno).first_or_404()
    db.session.delete(student)
    db.session.commit()
    flash('Deleted.', 'info')
    return redirect('/')

@app.route('/update/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    student = Student.query.filter_by(sno=sno).first_or_404()
    form = StudentForm(obj=student)
    if form.validate_on_submit():
        student.firstname = form.firstname.data.strip()
        student.lastname = form.lastname.data.strip()
        student.email = form.email.data.strip()
        student.phone = form.phone.data.strip()
        db.session.commit()
        flash('Updated.', 'success')
        return redirect('/')
    return render_template('update.html', student=student, form=form)

# Simple registration route to demonstrate password hashing
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        u = User(username=form.username.data.strip())
        u.set_password(form.password.data)
        db.session.add(u)
        db.session.commit()
        flash('User registered. Please log in.', 'success')
        return redirect('/')
    return render_template('register.html', form=form)

# Custom error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    # do not show error details to users
    db.session.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    # In production, set debug=False
    app.run(debug=True)
