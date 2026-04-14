from flask import Blueprint, render_template, request

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/dashboard')
def dashboard():
    return render_template('admin/dashboard.html')

@admin_bp.route('/upload_manual', methods=['GET', 'POST'])
def upload_manual():
    if request.method == 'POST':
        # Handle upload
        pass
    return render_template('admin/upload_manual.html')

@admin_bp.route('/manage_technicians')
def manage_techs():
    return render_template('admin/technicians.html')