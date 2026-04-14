from flask import Blueprint, render_template, request

customer_bp = Blueprint('customer', __name__)

@customer_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    solution = None
    if request.method == 'POST':
        issue = request.form['issue']
        solution = "Basic troubleshooting suggestion"
    return render_template('customer/dashboard.html', solution=solution)