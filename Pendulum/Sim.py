import svgwrite
import math

from pendulum_physics      import PendulumPhysics
from Pendulum_Visualiser   import PendulumVisualiser
from Energy_bar_visualiser import EnergyBarsVisualizer
from Styles                import add_styles

def create_pendulum_simulation(filename='pendie.svg', dark_mode=True):
    """Main function that orchestrates the simulation creation"""
    
    # Initialize SVG drawing
    dwg = svgwrite.Drawing(filename, size=('900px', '700px'), 
                          profile='full', viewBox='0 0 900 700')
    
    # Add styles
    dwg = add_styles(dwg)
    
    # Initialize physics
    physics = PendulumPhysics(length=250, mass=1.0, g=9.81, max_angle=30)
    keyframes = physics.generate_keyframes(num_frames=20)
    
    # Create pendulum visualization
    pendulum = PendulumVisualiser(dwg, pivot_x=450, pivot_y=60, length=250)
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
    create_pendulum_simulation('pendie.svg', dark_mode=True)
    print("\n📊 Open pendulum_accurate.svg in your browser!")