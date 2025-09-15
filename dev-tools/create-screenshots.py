#!/usr/bin/env python3
"""
Create placeholder PWA screenshots
"""

def create_screenshot_placeholder(width, height, filename):
    """Create a simple screenshot placeholder"""
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <!-- Background -->
  <rect width="{width}" height="{height}" fill="#f8f9fa"/>
  
  <!-- Header bar -->
  <rect x="0" y="0" width="{width}" height="60" fill="#003087"/>
  <text x="20" y="35" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="white">🇳🇴 Norwegian Vocab</text>
  
  <!-- Navigation tabs -->
  <rect x="0" y="60" width="{width}" height="50" fill="#e9ecef"/>
  <rect x="20" y="70" width="80" height="30" rx="5" fill="#e30613"/>
  <text x="60" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="white">Daily</text>
  <text x="160" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#666">Vocab</text>
  <text x="260" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#666">Progress</text>
  
  <!-- Main content area -->
  <rect x="20" y="130" width="{width-40}" height="200" rx="10" fill="white" stroke="#ddd" stroke-width="1"/>
  <text x="{width//2}" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#003087">Norwegian Vocabulary Learning</text>
  <text x="{width//2}" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#666">Intelligent spaced repetition system</text>
  <rect x="{width//2-60}" y="220" width="120" height="40" rx="20" fill="#e30613"/>
  <text x="{width//2}" y="243" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="white">Start Learning</text>
  
  <!-- Progress indicators -->
  <circle cx="60" cy="380" r="30" fill="none" stroke="#e30613" stroke-width="4"/>
  <text x="60" y="385" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#e30613">75%</text>
  <text x="60" y="420" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#666">Progress</text>
  
  <circle cx="{width-60}" cy="380" r="30" fill="none" stroke="#0be881" stroke-width="4"/>
  <text x="{width-60}" y="385" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#0be881">247</text>
  <text x="{width-60}" y="420" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#666">Words</text>
</svg>'''
    
    with open(filename, 'w') as f:
        f.write(svg_content)
    print(f"Created screenshot placeholder: {filename}")

# Create screenshots for different form factors
create_screenshot_placeholder(1280, 720, 'assets/screenshot1.svg')  # Desktop wide
create_screenshot_placeholder(750, 1334, 'assets/screenshot2.svg')  # Mobile narrow

print("Screenshot placeholders created!")