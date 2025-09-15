#!/usr/bin/env python3
"""
Simple icon generator using PIL (Pillow) to create PWA icons
Creates Norwegian flag-themed icons with book symbol
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    def create_icon(size):
        # Create image with Norwegian flag colors
        img = Image.new('RGBA', (size, size), '#003087')  # Norwegian blue background
        draw = ImageDraw.Draw(img)
        
        # Add simplified flag pattern
        stripe_height = size // 10
        cross_width = size // 8
        
        # Horizontal red stripes
        draw.rectangle([0, 0, size, stripe_height * 4], fill='#e30613')
        draw.rectangle([0, stripe_height * 6, size, size], fill='#e30613')
        
        # White cross
        draw.rectangle([0, stripe_height * 4, size, stripe_height * 6], fill='white')
        draw.rectangle([cross_width * 3, 0, cross_width * 5, size], fill='white')
        
        # Draw book icon in center
        book_size = size // 3
        book_x = (size - book_size) // 2
        book_y = (size - book_size) // 2
        
        # Book background
        draw.rectangle([book_x, book_y, book_x + book_size, book_y + book_size], 
                      fill='white', outline='#003087', width=2)
        
        # Book lines
        line_spacing = book_size // 6
        for i in range(3):
            y = book_y + line_spacing + (i * line_spacing)
            draw.line([book_x + 8, y, book_x + book_size - 8, y], fill='#003087', width=2)
        
        # "NO" text if size is large enough
        if size >= 128:
            try:
                font = ImageFont.load_default()
                text_bbox = draw.textbbox((0, 0), "NO", font=font)
                text_width = text_bbox[2] - text_bbox[0]
                text_height = text_bbox[3] - text_bbox[1]
                text_x = book_x + (book_size - text_width) // 2
                text_y = book_y + book_size - text_height - 4
                draw.text((text_x, text_y), "NO", fill='#e30613', font=font)
            except:
                pass  # Skip text if font issues
        
        return img
    
    # Generate all required icon sizes
    sizes = [72, 96, 128, 144, 152, 192, 384, 512]
    assets_dir = 'assets'
    
    print("Generating PWA icons with Python/PIL...")
    
    for size in sizes:
        img = create_icon(size)
        filename = f'{assets_dir}/icon-{size}x{size}.png'
        img.save(filename)
        print(f"Created: {filename}")
    
    # Create favicon
    favicon_img = create_icon(32)
    favicon_img.save(f'{assets_dir}/favicon.ico')
    favicon_img.save(f'{assets_dir}/favicon.png')
    print("Created: assets/favicon.ico and assets/favicon.png")
    
    print("Icon generation complete!")
    
except ImportError:
    print("PIL (Pillow) not available. Creating minimal placeholder icons...")
    
    # Fallback: create minimal SVG icons
    sizes = [72, 96, 128, 144, 152, 192, 384, 512]
    
    def create_svg_icon(size):
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">
  <rect width="{size}" height="{size}" fill="#003087"/>
  <rect x="0" y="0" width="{size}" height="{size//2.5:.0f}" fill="#e30613"/>
  <rect x="0" y="{size//1.67:.0f}" width="{size}" height="{size//2.5:.0f}" fill="#e30613"/>
  <rect x="0" y="{size//2.5:.0f}" width="{size}" height="{size//5:.0f}" fill="white"/>
  <rect x="{size//3:.0f}" y="0" width="{size//6:.0f}" height="{size}" fill="white"/>
  <circle cx="{size//2}" cy="{size//2}" r="{size//4}" fill="white" stroke="#003087" stroke-width="2"/>
  <text x="{size//2}" y="{size//1.8:.0f}" text-anchor="middle" font-family="Arial" font-size="{size//8}" font-weight="bold" fill="#003087">NO</text>
</svg>'''
    
    for size in sizes:
        svg_content = create_svg_icon(size)
        filename = f'assets/icon-{size}x{size}.svg'
        with open(filename, 'w') as f:
            f.write(svg_content)
        print(f"Created SVG placeholder: {filename}")
    
    # Create favicon SVG
    favicon_svg = create_svg_icon(32)
    with open('assets/favicon.svg', 'w') as f:
        f.write(favicon_svg)
    print("Created: assets/favicon.svg")