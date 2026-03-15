import svgwrite
import math

def create_accurate_shm_pendulum(filename='pendulum_accurate.svg'):
    dwg = svgwrite.Drawing(filename, size=('900px', '700px'), 
                          profile='full', viewBox='0 0 900 700')
    
    # Physics parameters
    length = 250  # pixels (visual scale)
    mass = 1.0    # kg
    g = 9.8       # m/s²
    max_angle = math.radians(30)  # 30 degrees max amplitude
    
    # Calculate energy values
    max_height = length * (1 - math.cos(max_angle))
    max_PE = mass * g * max_height  # Maximum potential energy
    max_KE = max_PE  # Maximum kinetic energy equals max PE
    
    # Add styles
    dwg.defs.add(dwg.style('''
        .text { font-family: Arial, sans-serif; font-size: 14px; fill: #333; }
        .title { font-family: Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #2c3e50; }
        .bar-bg { fill: #ecf0f1; stroke: #bdc3c7; stroke-width: 1; }
        .ke-bar { fill: #e74c3c; }
        .pe-bar { fill: #3498db; }
        .frame { fill: #34495e; stroke: #2c3e50; stroke-width: 2; }
    '''))
    
    # Create animation with proper physics-based keyframes
    num_frames = 20
    key_times = []
    ke_values = []
    pe_values = []
    angles = []
    
    for i in range(num_frames + 1):
        t = i / num_frames
        key_times.append(f"{t:.2f}")
        
        # SHM angle: θ = θ_max * sin(2πt)
        angle = max_angle * math.sin(2 * math.pi * t)
        angles.append(angle)
        
        # Calculate energies
        height = length * (1 - math.cos(angle))
        pe = mass * g * height
        ke = max_PE - pe
        
        # Scale to pixels for bars (max bar width = 300px)
        ke_values.append(int((ke / max_KE) * 300))
        pe_values.append(int((pe / max_PE) * 300))
    
    # Convert lists to strings for SVG animation - NO SPACES after semicolons!
    ke_values_str = ';'.join(str(v) for v in ke_values)
    pe_values_str = ';'.join(str(v) for v in pe_values)
    key_times_str = ';'.join(key_times)
    
    # ========== PENDULUM FRAME ==========
    # Top support
    dwg.add(dwg.rect(insert=(400, 50), size=(100, 10), 
                     class_='frame', rx=5, ry=5))
    
    # Pivot point coordinates
    pivot_x, pivot_y = 450, 60
    arm_length = 250
    
    # ========== DRAW THE ARC PATH (FIXED ORIENTATION) ==========
    # Calculate arc endpoints
    arc_start_x = pivot_x + arm_length * math.sin(-max_angle)
    arc_start_y = pivot_y + arm_length * math.cos(-max_angle)
    arc_end_x = pivot_x + arm_length * math.sin(max_angle)
    arc_end_y = pivot_y + arm_length * math.cos(max_angle)
    
    # Create a path for the arc (dashed line showing bob's path)
    # Using sweep flag 0 for correct counter-clockwise arc orientation
    arc_path = dwg.path(
        d=f"M {arc_start_x} {arc_start_y} A {arm_length} {arm_length} 0 0 0 {arc_end_x} {arc_end_y}",
        fill='none', stroke='#95a5a6', stroke_width=2, stroke_dasharray='5,3'
    )
    dwg.add(arc_path)
    
    # ========== PENDULUM ANIMATION ==========
    # Draw the string (will animate)
    string = dwg.line(start=(pivot_x, pivot_y), end=(pivot_x, pivot_y + arm_length),
                      stroke='#7f8c8d', stroke_width=2)
    
    # Animate the string's end point
    string.add(dwg.animate(
        attributeName='x2',
        values=';'.join(str(pivot_x + arm_length * math.sin(angle)) for angle in angles),
        keyTimes=key_times_str,
        dur='4s',
        repeatCount='indefinite',
        fill='freeze'
    ))
    string.add(dwg.animate(
        attributeName='y2',
        values=';'.join(str(pivot_y + arm_length * math.cos(angle)) for angle in angles),
        keyTimes=key_times_str,
        dur='4s',
        repeatCount='indefinite',
        fill='freeze'
    ))
    dwg.add(string)
    
    # Bob that follows the arc
    bob = dwg.circle(center=(pivot_x, pivot_y + arm_length), r=25,
                     fill='#e67e22', stroke='#d35400', stroke_width=2)
    
    # Animate bob position along the arc
    bob.add(dwg.animate(
        attributeName='cx',
        values=';'.join(str(pivot_x + arm_length * math.sin(angle)) for angle in angles),
        keyTimes=key_times_str,
        dur='4s',
        repeatCount='indefinite',
        fill='freeze'
    ))
    bob.add(dwg.animate(
        attributeName='cy',
        values=';'.join(str(pivot_y + arm_length * math.cos(angle)) for angle in angles),
        keyTimes=key_times_str,
        dur='4s',
        repeatCount='indefinite',
        fill='freeze'
    ))
    dwg.add(bob)
    
    # Add pivot point marker
    dwg.add(dwg.circle(center=(pivot_x, pivot_y), r=4, fill='#f1c40f', stroke='#e67e22', stroke_width=1))
    
    # ========== ENERGY BARS ==========
    # Title
    dwg.add(dwg.text('Energy Distribution (Accurate Physics)', insert=(200, 400), 
                     class_='title'))
    
    # Kinetic Energy Bar
    dwg.add(dwg.text('Kinetic Energy', insert=(200, 430), class_='text'))
    dwg.add(dwg.rect(insert=(200, 440), size=(300, 25), class_='bar-bg'))
    
    ke_bar = dwg.rect(insert=(200, 440), size=(0, 25), class_='ke-bar')
    ke_bar.add(dwg.animate(
        attributeName='width',
        values=ke_values_str,
        keyTimes=key_times_str,
        dur='4s',
        repeatCount='indefinite',
        fill='freeze'
    ))
    dwg.add(ke_bar)
    
    # Potential Energy Bar
    dwg.add(dwg.text('Potential Energy', insert=(200, 480), class_='text'))
    dwg.add(dwg.rect(insert=(200, 490), size=(300, 25), class_='bar-bg'))
    
    pe_bar = dwg.rect(insert=(200, 490), size=(300, 25), class_='pe-bar')
    pe_bar.add(dwg.animate(
        attributeName='width',
        values=pe_values_str,
        keyTimes=key_times_str,
        dur='4s',
        repeatCount='indefinite',
        fill='freeze'
    ))
    dwg.add(pe_bar)
    
    # Save the file
    dwg.save()
    print(f"🎯 Accurate physics simulation created: {filename}")

if __name__ == "__main__":
    create_accurate_shm_pendulum()
    print("\n📊 Open pendulum_accurate.svg in your browser!")