from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Создаем приложение
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gto_system.db'  # База данных для хранения информации
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Модели данных
class TestDate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    test_date = db.Column(db.Date, nullable=False)
    available = db.Column(db.Boolean, default=True)

class EmployeeVacation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_name = db.Column(db.String(100), nullable=False)
    vacation_date = db.Column(db.Date, nullable=False)

class Registration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    patronymic = db.Column(db.String(100), nullable=False)
    registration_date = db.Column(db.Date, nullable=False)
    test_date_id = db.Column(db.Integer, db.ForeignKey('test_date.id'), nullable=False)
    test_date = db.relationship('TestDate', backref=db.backref('registrations', lazy=True))

# Главная страница и форма регистрации
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        patronymic = request.form['patronymic']
        test_date_id = request.form['test_date']
        
        # Проверка на доступность теста (на случай отпуска)
        test_date = TestDate.query.get(test_date_id)
        if test_date:
            employee_vacation = EmployeeVacation.query.filter_by(vacation_date=test_date.test_date).first()
            if employee_vacation:
                return "На выбранную дату тестирования сотрудники в отпуске. Пожалуйста, выберите другую дату."
        
        # Создание новой регистрации
        new_registration = Registration(first_name=first_name, last_name=last_name, patronymic=patronymic,
                                        registration_date=datetime.now().date(), test_date_id=test_date_id)
        db.session.add(new_registration)
        db.session.commit()
        
        return redirect(url_for('index'))
    
    # Подтягиваем все доступные тестовые даты
    available_test_dates = TestDate.query.filter_by(available=True).all()
    return render_template('index.html', available_test_dates=available_test_dates)

# Заполнение базы тестовых дат для примера
@app.route('/add_test_dates', methods=['GET', 'POST'])
def add_test_dates():
    if request.method == 'POST':
        test_date = request.form['test_date']
        test_date_obj = datetime.strptime(test_date, '%Y-%m-%d').date()
        new_test_date = TestDate(test_date=test_date_obj)
        
        # Отладочный вывод для проверки
        print(f"Adding date: {new_test_date.test_date}")

        db.session.add(new_test_date)
        db.session.commit()

        # Еще раз проверим базу после добавления
        print(f"Date added: {new_test_date.test_date}")
        
        return redirect(url_for('add_test_dates'))
    
    return render_template('add_test_dates.html')

# Заполнение базы отпусков сотрудников для примера
@app.route('/add_vacations', methods=['GET', 'POST'])
def add_vacations():
    if request.method == 'POST':
        employee_name = request.form['employee_name']
        vacation_date = request.form['vacation_date']
        vacation_date_obj = datetime.strptime(vacation_date, '%Y-%m-%d').date()
        new_vacation = EmployeeVacation(employee_name=employee_name, vacation_date=vacation_date_obj)
        db.session.add(new_vacation)
        db.session.commit()
        return redirect(url_for('add_vacations'))
    
    return render_template('add_vacations.html')

# Инициализация базы данных при старте приложения
def create_db():
    with app.app_context():  # Создаем контекст приложения для работы с базой данных
        db.create_all()

if __name__ == '__main__':
    create_db()  # Явный вызов для создания базы данных
    app.run(debug=True)
