import svgwrite
import math

def create_shm_pendulum(filename='pendulum_shm.svg', width=800, height=600):
    # Create SVG drawing with proper dimensions
    dwg = svgwrite.Drawing(filename, size=(f'{width}px', f'{height}px'), 
                          profile='full', viewBox=f'0 0 {width} {height}')
    
    # Add styles
    dwg.defs.add(dwg.style('''
        .text { font-family: Arial, sans-serif; font-size: 14px; fill: #333; }
        .title { font-family: Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #2c3e50; }
        .bar-bg { fill: #ecf0f1; stroke: #bdc3c7; stroke-width: 1; }
        .ke-bar { fill: #e74c3c; }
        .pe-bar { fill: #3498db; }
        .frame { fill: #34495e; stroke: #2c3e50; stroke-width: 2; }
    '''))
    
    # ========== PENDULUM FRAME ==========
    # Top support
    dwg.add(dwg.rect(insert=(350, 50), size=(100, 10), 
                     class_='frame', rx=5, ry=5))
    
    # Pivot point
    dwg.add(dwg.circle(center=(400, 60), r=8, 
                       fill='#f1c40f', stroke='#e67e22', stroke_width=2))
    
    # ========== PENDULUM ANIMATION ==========
    # Pendulum arm (line that will animate)
    arm = dwg.line(start=(400, 60), end=(400, 300), 
                   stroke='#7f8c8d', stroke_width=3)
    
    # Add rotation animation to the arm - FIXED: No 'type' parameter
    arm.add(dwg.animateTransform(
        'rotate',  # First positional argument = transform type

        from_='-30 400 60',  # Start at -30 degrees around pivot
        to='30 400 60',       # End at 30 degrees around pivot
        dur='4s',
        repeatCount='indefinite',
        additive='sum',
        accumulate='none'
    ))
    dwg.add(arm)
    
    # Pendulum bob
    bob = dwg.circle(center=(400, 300), r=25, 
                     fill='#e67e22', stroke='#d35400', stroke_width=2)
    
    # Bob follows the arm's rotation - FIXED: No 'type' parameter
    bob.add(dwg.animateTransform(
        'rotate',  # First positional argument = transform type

        from_='-30 400 60',
        to='30 400 60',
        dur='4s',
        repeatCount='indefinite',
        additive='sum',
        accumulate='none'
    ))
    dwg.add(bob)
    
    # ========== ENERGY BARS SECTION ==========
    # Title for energy section
    dwg.add(dwg.text('Energy Distribution', insert=(150, 400), 
                     class_='title'))
    
    # Kinetic Energy Bar (Red)
    dwg.add(dwg.text('Kinetic Energy', insert=(150, 430), class_='text'))
    dwg.add(dwg.rect(insert=(150, 440), size=(300, 25), class_='bar-bg'))
    
    # KE bar that animates with the pendulum motion
    ke_bar = dwg.rect(insert=(150, 440), size=(0, 25), class_='ke-bar')
    ke_bar.add(dwg.animate(
    attributeName='width',
    values='0;280;0;280;0',
    keyTimes='0;0.25;0.5;0.75;1',
    dur='4s',
    repeatCount='indefinite',
    fill='freeze'
    ))
    dwg.add(ke_bar)
    dwg.add(dwg.text('0 J', insert=(460, 460), class_='text'))
    
    # Potential Energy Bar (Blue)
    dwg.add(dwg.text('Potential Energy', insert=(150, 490), class_='text'))
    dwg.add(dwg.rect(insert=(150, 500), size=(300, 25), class_='bar-bg'))
    
    # PE bar (inverse of KE)
    pe_bar = dwg.rect(insert=(150, 500), size=(300, 25), class_='pe-bar')
    pe_bar.add(dwg.animate(
    attributeName='width',
    values='300;20;300;20;300',
    keyTimes='0;0.25;0.5;0.75;1',
    dur='4s',
    repeatCount='indefinite',
    fill='freeze'
    ))
    dwg.add(pe_bar)
    dwg.add(dwg.text('300 J', insert=(460, 520), class_='text'))
    
    # ========== ADDITIONAL INFO ==========
    # Total Energy indicator
    dwg.add(dwg.line(start=(150, 550), end=(450, 550), 
                     stroke='#27ae60', stroke_width=2, stroke_dasharray='5,5'))
    dwg.add(dwg.text('Total Energy (Constant)', insert=(150, 570), 
                     class_='text', fill='#27ae60'))
    
    # Phase indicator
    dwg.add(dwg.text('Pendulum Phase:', insert=(500, 430), class_='text'))
    
    # Phase indicator ball that moves left/right with pendulum
    phase_ball = dwg.circle(center=(600, 445), r=10, fill='#9b59b6')
    phase_ball.add(dwg.animate(
    attributeName='cx',
    values='560;640;560;640;560',
    keyTimes='0;0.25;0.5;0.75;1',
    dur='4s',
    repeatCount='indefinite'
    ))
    dwg.add(phase_ball)
    
    # Energy values display
    dwg.add(dwg.text('KE: Fluctuating', insert=(500, 480), class_='text', fill='#e74c3c'))
    dwg.add(dwg.text('PE: Fluctuating', insert=(500, 510), class_='text', fill='#3498db'))
    
    # ========== PENDULUM ARC VISUALIZATION ==========
    # Draw the arc path
    arc_path = dwg.path(d='M 370 100 Q 400 50 430 100', 
                        fill='none', stroke='#bdc3c7', stroke_width=1, 
                        stroke_dasharray='5,3')
    dwg.add(arc_path)
    
    # Save the file
    dwg.save()
    print(f"✨ SHM Pendulum simulation created: {filename}")
    print("📊 Open this file in a web browser to see the animation!")

if __name__ == "__main__":
    # Create the simulation
    create_shm_pendulum()
    
    print("\n📝 Physics Concepts Demonstrated:")
    print("• Conservation of Mechanical Energy (E_total = KE + PE)")
    print("• Simple Harmonic Motion (sinusoidal oscillation)")
    print("• Energy transformation between kinetic and potential forms")
    print("• Phase relationship (KE and PE are 90° out of phase)")