from flask import Flask, request, jsonify, send_file, render_template
from flask_cors import CORS
from PIL import Image
import numpy as np
import os
from werkzeug.utils import secure_filename
import io

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max

def encode_pdf_to_image(pdf_data, image_path):
    """Encode PDF bytes into an image."""
    img = Image.open(image_path)
    img_array = np.array(img)
    
    pdf_size = len(pdf_data)
    max_bytes = (img_array.size // 8) - 4
    
    if pdf_size > max_bytes:
        raise ValueError(f"PDF too large. Max: {max_bytes} bytes, PDF: {pdf_size} bytes")
    
    size_binary = format(pdf_size, '032b')
    pdf_binary = ''.join(format(byte, '08b') for byte in pdf_data)
    full_binary = size_binary + pdf_binary
    
    flat_img = img_array.flatten()
    for i, bit in enumerate(full_binary):
        flat_img[i] = (flat_img[i] & 0xFE) | int(bit)
    
    encoded_array = flat_img.reshape(img_array.shape)
    return Image.fromarray(encoded_array.astype('uint8'))

def decode_pdf_from_image(image_path):
    """Decode PDF bytes from an image."""
    img = Image.open(image_path)
    img_array = np.array(img)
    flat_img = img_array.flatten()
    
    size_binary = ''.join(str(flat_img[i] & 1) for i in range(32))
    pdf_size = int(size_binary, 2)
    
    pdf_binary = ''.join(str(flat_img[i] & 1) for i in range(32, 32 + pdf_size * 8))
    
    pdf_bytes = bytearray()
    for i in range(0, len(pdf_binary), 8):
        byte = pdf_binary[i:i+8]
        pdf_bytes.append(int(byte, 2))
    
    return bytes(pdf_bytes)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encode', methods=['POST'])
def encode():
    try:
        if 'pdf' not in request.files or 'image' not in request.files:
            return jsonify({'error': 'PDF and image files required'}), 400
        
        pdf_file = request.files['pdf']
        image_file = request.files['image']
        
        if pdf_file.filename == '' or image_file.filename == '':
            return jsonify({'error': 'No files selected'}), 400
        
        # Read PDF data
        pdf_data = pdf_file.read()
        
        # Save image temporarily
        image_filename = secure_filename(image_file.filename)
        image_path = os.path.join(UPLOAD_FOLDER, image_filename)
        image_file.save(image_path)
        
        # Encode
        encoded_img = encode_pdf_to_image(pdf_data, image_path)
        
        # Save encoded image
        output_filename = f"encoded_{image_filename.rsplit('.', 1)[0]}.png"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        encoded_img.save(output_path, 'PNG')
        
        # Cleanup
        os.remove(image_path)
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'pdf_size': len(pdf_data),
            'message': 'PDF encoded successfully'
        })
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Encoding failed: {str(e)}'}), 500

@app.route('/decode', methods=['POST'])
def decode():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'Image file required'}), 400
        
        image_file = request.files['image']
        
        if image_file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save image temporarily
        image_filename = secure_filename(image_file.filename)
        image_path = os.path.join(UPLOAD_FOLDER, image_filename)
        image_file.save(image_path)
        
        # Decode
        pdf_data = decode_pdf_from_image(image_path)
        
        # Save decoded PDF
        output_filename = f"decoded_{image_filename.rsplit('.', 1)[0]}.pdf"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        
        with open(output_path, 'wb') as f:
            f.write(pdf_data)
        
        # Cleanup
        os.remove(image_path)
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'pdf_size': len(pdf_data),
            'message': 'PDF decoded successfully'
        })
    
    except Exception as e:
        return jsonify({'error': f'Decoding failed: {str(e)}'}), 500

@app.route('/download/<filename>')
def download(filename):
    try:
        file_path = os.path.join(OUTPUT_FOLDER, secure_filename(filename))
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
