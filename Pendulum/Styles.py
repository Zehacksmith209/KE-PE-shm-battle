import svgwrite
import math

def add_styles(dwg, dark_mode=True):
    """Add all CSS styles to SVG - toggle dark_mode=True for dark theme"""
    
    if dark_mode:
        # 🌙 DARK MODE COLORS
        dwg.defs.add(dwg.style('''
            .text { font-family: Arial, sans-serif; font-size: 14px; fill: #e0e0e0; }
            .title { font-family: Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #ffffff; }
            .bar-bg { fill: #2d2d2d; stroke: #4a4a4a; stroke-width: 1; }
            .ke-bar { fill: #ff6b6b; }  /* Softer red for dark mode */
            .pe-bar { fill: #5f9ea0; }  /* Cadet blue - easier on eyes */
            .frame { fill: #4a4a4a; stroke: #666666; stroke-width: 2; }
            .arc-path { stroke: #666666; }
            .total-energy { stroke: #6b8e23; }  /* Olive green */
        '''))
    else:
        # ☀️ LIGHT MODE COLORS (your original)
        dwg.defs.add(dwg.style('''
            .text { font-family: Arial, sans-serif; font-size: 14px; fill: #333; }
            .title { font-family: Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #2c3e50; }
            .bar-bg { fill: #ecf0f1; stroke: #bdc3c7; stroke-width: 1; }
            .ke-bar { fill: #e74c3c; }
            .pe-bar { fill: #3498db; }
            .frame { fill: #34495e; stroke: #2c3e50; stroke-width: 2; }
        '''))


        # Add this line to create a dark background
    dwg.add(dwg.rect(insert=(0, 0), size=('100%', '100%'), fill='#1a1a1a'))
    
    return dwg