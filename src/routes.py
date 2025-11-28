from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
# from src.firebase import get_db # Import when needed to avoid circular or early init issues

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/login')
def login():
    return render_template('login.html')

@main_bp.route('/dashboard')
def dashboard():
    # TODO: Add auth check
    return render_template('dashboard.html')

@main_bp.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    # Process file here
    return jsonify({'status': 'success', 'filename': file.filename})
