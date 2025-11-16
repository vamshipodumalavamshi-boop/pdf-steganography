from PIL import Image
import numpy as np
import os

def decode_pdf_from_image(image_path, output_pdf_path):
    """
    Decode a PDF file from an encoded image using LSB steganography.
    
    Args:
        image_path: Path to the encoded image
        output_pdf_path: Path to save the extracted PDF
    """
    # Load the encoded image
    img = Image.open(image_path)
    img_array = np.array(img)
    
    # Flatten image array
    flat_img = img_array.flatten()
    
    # Extract the first 32 bits for PDF size
    size_binary = ''.join(str(flat_img[i] & 1) for i in range(32))
    pdf_size = int(size_binary, 2)
    
    print(f"Extracting PDF of size: {pdf_size} bytes")
    
    # Extract PDF data bits
    pdf_binary = ''.join(str(flat_img[i] & 1) for i in range(32, 32 + pdf_size * 8))
    
    # Convert binary to bytes
    pdf_bytes = bytearray()
    for i in range(0, len(pdf_binary), 8):
        byte = pdf_binary[i:i+8]
        pdf_bytes.append(int(byte, 2))
    
    # Save the PDF file
    with open(output_pdf_path, 'wb') as f:
        f.write(pdf_bytes)
    
    print(f"✓ PDF decoded successfully to {output_pdf_path}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) != 3:
        print("Usage: python decode.py <encoded_image> <output_pdf>")
        print("Example: python decode.py encoded.png extracted.pdf")
        sys.exit(1)
    
    encoded_image = sys.argv[1]
    output_pdf = sys.argv[2]
    
    if not os.path.exists(encoded_image):
        print(f"Error: Encoded image '{encoded_image}' not found")
        sys.exit(1)
    
    decode_pdf_from_image(encoded_image, output_pdf)
