#!/usr/bin/env python3
"""
Create minimal PNG icons using available tools
"""

import os
import subprocess

def create_png_from_svg():
    """Try to convert SVG to PNG using available tools"""
    sizes = [72, 96, 128, 144, 152, 192, 384, 512]
    
    # Try different conversion methods
    conversion_methods = [
        ['rsvg-convert', '--width', '{size}', '--height', '{size}', 'assets/icon-base.svg', '-o'],
        ['convert', 'assets/icon-base.svg', '-resize', '{size}x{size}'],
        ['magick', 'assets/icon-base.svg', '-resize', '{size}x{size}']
    ]
    
    successful_method = None
    
    for method in conversion_methods:
        try:
            # Test with smallest size first
            test_size = 72
            test_output = f'assets/icon-{test_size}x{test_size}.png'
            
            if method[0] in ['rsvg-convert']:
                cmd = [method[0]] + method[1:-1]
                cmd[2] = str(test_size)
                cmd[4] = str(test_size)
                cmd += [method[-1], test_output]
            else:
                cmd = method[:-1]
                cmd[2] = cmd[2].format(size=test_size)
                cmd.append(test_output)
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0 and os.path.exists(test_output):
                successful_method = method
                print(f"Using conversion method: {method[0]}")
                break
                
        except (subprocess.CalledProcessError, FileNotFoundError):
            continue
    
    if successful_method:
        # Generate all sizes
        for size in sizes:
            output_file = f'assets/icon-{size}x{size}.png'
            
            if successful_method[0] == 'rsvg-convert':
                cmd = [successful_method[0]] + successful_method[1:-1]
                cmd[2] = str(size)
                cmd[4] = str(size)
                cmd += [successful_method[-1], output_file]
            else:
                cmd = successful_method[:-1]
                cmd[2] = cmd[2].format(size=size)
                cmd.append(output_file)
            
            try:
                subprocess.run(cmd, check=True, capture_output=True)
                print(f"Generated: {output_file}")
            except subprocess.CalledProcessError as e:
                print(f"Failed to generate {output_file}: {e}")
                create_placeholder_data(output_file, size)
    else:
        print("No image conversion tools found. Creating data placeholders...")
        for size in sizes:
            output_file = f'assets/icon-{size}x{size}.png'
            create_placeholder_data(output_file, size)

def create_placeholder_data(filename, size):
    """Create a minimal PNG data placeholder"""
    # Create minimal 1x1 PNG data (valid but tiny)
    png_header = bytes([
        0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A,  # PNG signature
        0x00, 0x00, 0x00, 0x0D,  # IHDR length
        0x49, 0x48, 0x44, 0x52,  # IHDR
        0x00, 0x00, 0x00, 0x01,  # Width: 1
        0x00, 0x00, 0x00, 0x01,  # Height: 1
        0x08, 0x02, 0x00, 0x00, 0x00,  # Bit depth: 8, Color type: 2 (RGB), Compression: 0, Filter: 0, Interlace: 0
        0x90, 0x77, 0x53, 0xDE,  # CRC
        0x00, 0x00, 0x00, 0x0C,  # IDAT length
        0x49, 0x44, 0x41, 0x54,  # IDAT
        0x08, 0xD7, 0x63, 0xF8, 0x0F, 0x00, 0x00, 0x01, 0x00, 0x01,  # Compressed data (red pixel)
        0x5C, 0x6F, 0x80, 0x40,  # CRC
        0x00, 0x00, 0x00, 0x00,  # IEND length
        0x49, 0x45, 0x4E, 0x44,  # IEND
        0xAE, 0x42, 0x60, 0x82   # CRC
    ])
    
    with open(filename, 'wb') as f:
        f.write(png_header)
    print(f"Created minimal PNG placeholder: {filename}")

if __name__ == "__main__":
    create_png_from_svg()