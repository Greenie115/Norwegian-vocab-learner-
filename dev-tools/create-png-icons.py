#!/usr/bin/env python3
"""
Create PNG icons for GitHub Pages compatibility
Uses Python's built-in libraries to create simple PNG icons
"""

def create_minimal_png(width, height, output_path):
    """Create a minimal valid PNG file with Norwegian flag colors"""
    
    # Create a simple PNG with Norwegian flag pattern
    # This is a minimal implementation - for production you'd want actual graphics
    
    # PNG header
    png_signature = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    
    # For simplicity, create a solid color PNG (Norwegian red)
    # This is just to ensure we have valid PNG files for PWA compatibility
    
    # IHDR chunk
    ihdr_data = (width).to_bytes(4, 'big') + (height).to_bytes(4, 'big')
    ihdr_data += bytes([8, 2, 0, 0, 0])  # 8-bit RGB, no compression, no filter, no interlace
    
    import zlib
    
    # Simple red pixel data for Norwegian flag red (#e30613)
    red_pixel = bytes([0xe3, 0x06, 0x13])  # RGB values for Norwegian red
    
    # Create image data (simplified - just fill with red)
    image_data = b''
    for y in range(height):
        row_data = bytes([0])  # Filter type: None
        for x in range(width):
            row_data += red_pixel
        image_data += row_data
    
    # Compress image data
    compressed_data = zlib.compress(image_data)
    
    # Build PNG
    def create_chunk(chunk_type, data):
        length = len(data).to_bytes(4, 'big')
        chunk_data = chunk_type + data
        crc = zlib.crc32(chunk_data) & 0xffffffff
        return length + chunk_data + crc.to_bytes(4, 'big')
    
    png_data = png_signature
    png_data += create_chunk(b'IHDR', ihdr_data)
    png_data += create_chunk(b'IDAT', compressed_data)
    png_data += create_chunk(b'IEND', b'')
    
    # Write to file
    with open(output_path, 'wb') as f:
        f.write(png_data)
    
    print(f"Created PNG icon: {output_path}")

def create_core_png_icons():
    """Create the essential PNG icons for PWA compatibility"""
    
    # Create the most important sizes for PWA
    sizes = [192, 512]  # These are the core PWA requirements
    
    print("Creating core PNG icons for PWA compatibility...")
    
    for size in sizes:
        output_path = f'../assets/icon-{size}x{size}.png'
        create_minimal_png(size, size, output_path)
    
    # Copy 192 as favicon
    import shutil
    shutil.copy('../assets/icon-192x192.png', '../assets/favicon.png')
    print("Created favicon.png")
    
    print("Core PNG icons created successfully!")
    print("Note: These are minimal solid-color icons. For better icons, use image editing software.")

if __name__ == "__main__":
    create_core_png_icons()