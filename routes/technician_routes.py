from flask import Blueprint, render_template, request
from services.rag_engine import RAGEngine

tech_bp = Blueprint('technician', __name__)
rag = RAGEngine()

@tech_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    response = None
    if request.method == 'POST':
        question = request.form['question']
        response = rag.query(question)
    return render_template('technician/dashboard.html', response=response)