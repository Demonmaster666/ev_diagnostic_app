from flask import Blueprint, render_template, request, redirect

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        # Dummy role logic (replace with DB lookup)
        if email == 'admin@gmail.com':
            return redirect('/admin/dashboard')
        elif email.endswith('@tech.com'):
            return redirect('/technician/dashboard')
        else:
            return redirect('/customer/dashboard')

    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Save customer to DB
        return redirect('/')
    return render_template('register.html')