# 🔒 PDF Steganography Web Application

A modern web application that hides PDF files inside images using LSB (Least Significant Bit) steganography. Built with Flask backend and vanilla JavaScript frontend.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- 🖼️ **Hide PDFs in Images** - Encode any PDF file into a cover image
- 📄 **Extract PDFs** - Decode hidden PDFs from encoded images
- 🎨 **Beautiful UI** - Modern, responsive web interface
- 🔐 **Secure** - LSB steganography makes changes imperceptible
- 🚀 **Easy to Use** - Drag & drop file uploads
- 💾 **Direct Downloads** - Download encoded images and extracted PDFs

## 🎯 Live Demo

[Try it live on Render](https://your-app.onrender.com) *(Deploy to get your URL)*

## 📸 Screenshots

### Encode Tab
Upload a PDF and cover image to hide the PDF inside the image.

### Decode Tab
Upload an encoded image to extract the hidden PDF.

## 🛠️ Technology Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Image Processing:** Pillow (PIL)
- **Numerical Operations:** NumPy
- **Steganography:** LSB (Least Significant Bit) technique

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/steganography-pdf.git
cd steganography-pdf
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and go to:
```
http://127.0.0.1:5000
```

## 📖 Usage

### Web Interface

1. **Encode a PDF:**
   - Go to the "Encode" tab
   - Select a PDF file to hide
   - Select a cover image (PNG/JPG)
   - Click "Encode PDF"
   - Download the encoded image

2. **Decode a PDF:**
   - Go to the "Decode" tab
   - Select the encoded image
   - Click "Decode PDF"
   - Download the extracted PDF

### Command Line (Optional)

**Encode:**
```bash
python encode.py document.pdf cover.png output.png
```

**Decode:**
```bash
python decode.py output.png extracted.pdf
```

## 🔬 How It Works

### LSB Steganography

The application uses **Least Significant Bit (LSB)** steganography:

1. **Encoding:**
   - Reads the PDF file as binary data
   - Stores the file size in the first 32 bits
   - Modifies the least significant bit of each pixel to store PDF data
   - Saves as PNG to preserve exact pixel values

2. **Decoding:**
   - Reads the first 32 bits to get the PDF size
   - Extracts the LSB from each pixel
   - Reconstructs the PDF file from the binary data

3. **Why LSB?**
   - Changes are imperceptible to human eye
   - Modifying the last bit of pixel values (0-255) creates minimal visual difference
   - Example: 10110101 → 10110100 (181 → 180, unnoticeable)

## 📁 Project Structure

```
steganography-pdf/
├── app.py                 # Flask backend API
├── encode.py              # CLI encoding script
├── decode.py              # CLI decoding script
├── requirements.txt       # Python dependencies
├── Procfile              # Deployment configuration
├── runtime.txt           # Python version
├── templates/
│   └── index.html        # Web interface
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
├── uploads/              # Temporary uploads (gitignored)
└── outputs/              # Generated files (gitignored)
```

## 🌐 Deployment

### Deploy on Render (Free)

1. Push your code to GitHub
2. Sign up at [Render.com](https://render.com)
3. Create a new Web Service
4. Connect your GitHub repository
5. Deploy with these settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## ⚠️ Important Notes

- **Use PNG format** for encoded images (JPEG compression corrupts hidden data)
- **Image size matters** - Cover image must be large enough to hold the PDF
- **File size calculation:** Max PDF size ≈ (Image Width × Height × 3) / 8 bytes
- Example: 800×600 image can hold ~180KB PDF

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest new features
- Submit pull requests

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

Created by [Your Name]

## 🙏 Acknowledgments

- LSB Steganography technique
- Flask framework
- Pillow library for image processing

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

⭐ Star this repo if you find it useful!
