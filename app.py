from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_animal_image', methods=['POST'])
def get_animal_image():
    animal = request.json.get('animal')
    
    # Map animals to their image paths
    animal_images = {
        'cat': '/static/images/cat.jpg',
        'dog': '/static/images/dog.jpg',
        'elephant': '/static/images/elephant.jpg'
    }
    
    if animal in animal_images:
        return jsonify({'success': True, 'image_path': animal_images[animal]})
    else:
        return jsonify({'success': False, 'error': 'Invalid animal selected'})

@app.route('/upload_file', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': 'No file uploaded'})
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'})
    
    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Get file information
        file_size = os.path.getsize(file_path)
        file_type = file.content_type or 'Unknown'
        
        return jsonify({
            'success': True,
            'filename': filename,
            'file_size': file_size,
            'file_type': file_type
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
