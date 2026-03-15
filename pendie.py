import svgwrite
import math

# ========== 1. PHYSICS ENGINE MODULE ==========
class PendulumPhysics:
    """Handles all physics calculations"""
    
    def __init__(self, length=250, mass=1.0, g=9.8, max_angle_deg=30):
        self.length = length
        self.mass = mass
        self.g = g
        self.max_angle = math.radians(max_angle_deg)
        self.max_height = length * (1 - math.cos(self.max_angle))
        self.max_PE = mass * g * self.max_height
        self.max_KE = self.max_PE
        
    def calculate_angle(self, t):
        """θ = θ_max * sin(2πt)"""
        return self.max_angle * math.sin(2 * math.pi * t)
    
    def calculate_energies(self, angle):
        """Calculate PE and KE at given angle"""
        height = self.length * (1 - math.cos(angle))
        pe = self.mass * self.g * height
        ke = self.max_PE - pe
        return ke, pe

    def generate_keyframes(self, num_frames=20):
        """Generate animation keyframes"""
        keyframes = []
        for i in range(num_frames + 1):
            t = i / num_frames
            angle = self.calculate_angle(t)
            ke, pe = self.calculate_energies(angle)
            
            keyframes.append({
                'time': t,
                'time_str': f"{t:.2f}",
                'angle': angle,
                'angle_deg': math.degrees(angle),
                'ke': ke,
                'pe': pe,
                'ke_scaled': int((ke / self.max_KE) * 300),
                'pe_scaled': int((pe / self.max_PE) * 300)
            })
        return keyframes

# ========== 2. SVG STYLES MODULE ==========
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

# ========== 3. PENDULUM VISUALIZATION MODULE ==========
class PendulumVisualizer:
    """Creates and animates the pendulum visuals"""
    
    def __init__(self, dwg, pivot_x=450, pivot_y=60, length=250):
        self.dwg = dwg
        self.pivot_x = pivot_x
        self.pivot_y = pivot_y
        self.length = length
        
    def draw_frame(self):
        """Draw the top support and pivot"""
        # Top support
        self.dwg.add(self.dwg.rect(
            insert=(400, 50), size=(100, 10), 
            class_='frame', rx=5, ry=5
        ))
        # Pivot point
        self.dwg.add(self.dwg.circle(
            center=(self.pivot_x, self.pivot_y), r=8,
            fill='#f1c40f', stroke='#e67e22', stroke_width=2
        ))
        
    def draw_arc_path(self, max_angle):
        """Draw the dashed arc showing pendulum path"""
        arc_start_x = self.pivot_x + self.length * math.sin(-max_angle)
        arc_start_y = self.pivot_y + self.length * math.cos(-max_angle)
        arc_end_x = self.pivot_x + self.length * math.sin(max_angle)
        arc_end_y = self.pivot_y + self.length * math.cos(max_angle)
        
        arc_path = self.dwg.path(
            d=f"M {arc_start_x} {arc_start_y} A {self.length} {self.length} 0 0 0 {arc_end_x} {arc_end_y}",
            fill='none', stroke='#95a5a6', stroke_width=2, stroke_dasharray='5,3'
        )
        self.dwg.add(arc_path)
        
    def create_animated_pendulum(self, keyframes):
        """Create pendulum with animations"""
        # Convert keyframes to animation strings
        angles_str = ';'.join(str(kf['angle_deg']) for kf in keyframes)
        x_positions = ';'.join(
            str(self.pivot_x + self.length * math.sin(kf['angle'])) 
            for kf in keyframes
        )
        y_positions = ';'.join(
            str(self.pivot_y + self.length * math.cos(kf['angle'])) 
            for kf in keyframes
        )
        key_times_str = ';'.join(kf['time_str'] for kf in keyframes)
        
        # Draw string
        string = self.dwg.line(
            start=(self.pivot_x, 
                   self.pivot_y), 
            end=(self.pivot_x, 
                 self.pivot_y + self.length),
            stroke='#7f8c8d', 
            stroke_width=2
        )
        
        # Add animations to string
        string.add(self.dwg.animate(
            attributeName='x2', values=x_positions,
            keyTimes=key_times_str, dur='4s', 
            repeatCount='indefinite', fill='freeze'
        ))
        string.add(self.dwg.animate(
            attributeName='y2', values=y_positions,
            keyTimes=key_times_str, dur='4s', 
            repeatCount='indefinite', fill='freeze'
        ))
        self.dwg.add(string)
        
        # Draw and animate bob
        bob = self.dwg.circle(
            center=(self.pivot_x, self.pivot_y + self.length), r=25,
            fill='#e67e22', stroke='#d35400', stroke_width=2
        )
        
        bob.add(self.dwg.animate(
            attributeName='cx', values=x_positions,
            keyTimes=key_times_str, dur='4s', 
            repeatCount='indefinite', fill='freeze'
        ))
        bob.add(self.dwg.animate(
            attributeName='cy', values=y_positions,
            keyTimes=key_times_str, dur='4s', 
            repeatCount='indefinite', fill='freeze'
        ))
        self.dwg.add(bob)

# ========== 4. ENERGY BARS VISUALIZATION MODULE ==========
class EnergyBarsVisualizer:
    """Creates and animates the energy bars"""
    
    def __init__(self, dwg, start_x=200, bar_width=300):
        self.dwg = dwg
        self.start_x = start_x
        self.bar_width = bar_width
        
    def draw_title(self):
        """Add energy section title"""
        self.dwg.add(self.dwg.text(
            'Energy Distribution (Accurate Physics)', 
            insert=(self.start_x, 400), class_='title'
        ))
        
    def create_animated_bars(self, keyframes):
        """Create KE and PE bars with animations"""
        ke_values_str = ';'.join(str(kf['ke_scaled']) for kf in keyframes)
        pe_values_str = ';'.join(str(kf['pe_scaled']) for kf in keyframes)
        key_times_str = ';'.join(kf['time_str'] for kf in keyframes)
        
        # Kinetic Energy Bar
        self.dwg.add(self.dwg.text('Kinetic Energy', insert=(self.start_x, 430), class_='text'))
        self.dwg.add(self.dwg.rect(
            insert=(self.start_x, 440), size=(self.bar_width, 25), class_='bar-bg'
        ))
        
        ke_bar = self.dwg.rect(
            insert=(self.start_x, 440), size=(0, 25), class_='ke-bar'
        )
        ke_bar.add(self.dwg.animate(
            attributeName='width', values=ke_values_str,
            keyTimes=key_times_str, dur='4s',
            repeatCount='indefinite', fill='freeze'
        ))
        self.dwg.add(ke_bar)
        
        # Potential Energy Bar
        self.dwg.add(self.dwg.text('Potential Energy', insert=(self.start_x, 480), class_='text'))
        self.dwg.add(self.dwg.rect(
            insert=(self.start_x, 490), size=(self.bar_width, 25), class_='bar-bg'
        ))
        
        pe_bar = self.dwg.rect(
            insert=(self.start_x, 490), size=(self.bar_width, 25), class_='pe-bar'
        )
        pe_bar.add(self.dwg.animate(
            attributeName='width', values=pe_values_str,
            keyTimes=key_times_str, dur='4s',
            repeatCount='indefinite', fill='freeze'
        ))
        self.dwg.add(pe_bar)
        
        # Total energy indicator
        self.dwg.add(self.dwg.line(
            start=(self.start_x, 550), end=(self.start_x + self.bar_width, 550),
            stroke='#27ae60', stroke_width=2, stroke_dasharray='5,5'
        ))
        self.dwg.add(self.dwg.text(
            'Total Energy (Constant)', insert=(self.start_x, 570),
            class_='text', fill='#27ae60'
        ))

# ========== 5. MAIN CONTROLLER MODULE ==========
def create_pendulum_simulation(filename='pendie.svg', dark_mode=True):
    """Main function that orchestrates the simulation creation"""
    
    # Initialize SVG drawing
    dwg = svgwrite.Drawing(filename, size=('900px', '700px'), 
                          profile='full', viewBox='0 0 900 700')
    
    # Add styles
    dwg = add_styles(dwg)
    
    # Initialize physics
    physics = PendulumPhysics(length=250, mass=1.0, g=9.8, max_angle_deg=30)
    keyframes = physics.generate_keyframes(num_frames=20)
    
    # Create pendulum visualization
    pendulum = PendulumVisualizer(dwg, pivot_x=450, pivot_y=60, length=250)
    pendulum.draw_frame()
    pendulum.draw_arc_path(physics.max_angle)
    pendulum.create_animated_pendulum(keyframes)
    
    # Create energy bars visualization
    energy_bars = EnergyBarsVisualizer(dwg, start_x=200, bar_width=300)
    energy_bars.draw_title()
    energy_bars.create_animated_bars(keyframes)
    
    # Save the file
    dwg.save()
    print(f"🎯 Pendulum simulation created: {filename}")
    return dwg

# ========== 6. MAIN EXECUTION ==========
if __name__ == "__main__":
    create_pendulum_simulation()
    print("\n📊 Open pendulum_accurate.svg in your browser!")