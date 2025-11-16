from PIL import Image
import numpy as np
import os

def encode_pdf_to_image(pdf_path, image_path, output_path):
    """
    Encode a PDF file into an image using LSB steganography.
    
    Args:
        pdf_path: Path to the PDF file to hide
        image_path: Path to the cover image
        output_path: Path to save the encoded image
    """
    # Read the PDF file as binary
    with open(pdf_path, 'rb') as f:
        pdf_data = f.read()
    
    # Load the cover image
    img = Image.open(image_path)
    img_array = np.array(img)
    
    # Calculate if image can hold the PDF
    pdf_size = len(pdf_data)
    max_bytes = (img_array.size // 8) - 32  # Reserve 32 bits for size
    
    if pdf_size > max_bytes:
        raise ValueError(f"PDF too large. Max size: {max_bytes} bytes, PDF size: {pdf_size} bytes")
    
    # Convert PDF size to 32-bit binary
    size_binary = format(pdf_size, '032b')
    
    # Convert PDF data to binary
    pdf_binary = ''.join(format(byte, '08b') for byte in pdf_data)
    
    # Combine size and data
    full_binary = size_binary + pdf_binary
    
    # Flatten image array for easier manipulation
    flat_img = img_array.flatten()
    
    # Encode binary data into LSB of image pixels
    for i, bit in enumerate(full_binary):
        flat_img[i] = (flat_img[i] & 0xFE) | int(bit)
    
    # Reshape back to original image shape
    encoded_array = flat_img.reshape(img_array.shape)
    
    # Save the encoded image
    encoded_img = Image.fromarray(encoded_array.astype('uint8'))
    encoded_img.save(output_path, 'PNG')
    
    print(f"✓ PDF encoded successfully into {output_path}")
    print(f"  PDF size: {pdf_size} bytes")
    print(f"  Image capacity: {max_bytes} bytes")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) != 4:
        print("Usage: python encode.py <pdf_file> <cover_image> <output_image>")
        print("Example: python encode.py document.pdf cover.png encoded.png")
        sys.exit(1)
    
    pdf_file = sys.argv[1]
    cover_image = sys.argv[2]
    output_image = sys.argv[3]
    
    if not os.path.exists(pdf_file):
        print(f"Error: PDF file '{pdf_file}' not found")
        sys.exit(1)
    
    if not os.path.exists(cover_image):
        print(f"Error: Cover image '{cover_image}' not found")
        sys.exit(1)
    
    encode_pdf_to_image(pdf_file, cover_image, output_image)
