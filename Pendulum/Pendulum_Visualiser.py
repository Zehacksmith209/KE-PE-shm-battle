import svgwrite
import math

from pendulum_physics      import PendulumPhysics
from Energy_bar_visualiser import EnergyBarsVisualizer
from Styles                import add_styles

class PendulumVisualiser:
    def __init__(self,dwg,pivot_x,pivot_y,length=250):
        self.dwg=dwg
        self.pivot_x=pivot_x
        self.pivot_y=pivot_y
        self.length=length
    
    def draw_frame(self):
        rectangie = self.dwg.rect(
                    insert = (400, 50), 
                    size=(100, 10), 
                    class_='frame', 
                    rx=5, 
                    ry=5
                    )
        self.dwg.add(rectangie)
                    

        golla_hinge = self.dwg.circle(
                center = (self.pivot_x,
                          self.pivot_y),
                r=8,
                fill='#f1c40f',
                stroke="#e67e22",
                stroke_width=2
                )
        self.dwg.add(golla_hinge)
            

    def draw_arc_path(self, max_angle):
        arc_start_x = self.pivot_x + self.length * math.sin(-max_angle)
        arc_start_y = self.pivot_y + self.length * math.cos(-max_angle)
        arc_end_x = self.pivot_x + self.length * math.sin(max_angle)
        arc_end_y = self.pivot_y + self.length * math.cos(max_angle)

        arc_path = self.dwg.path(

                        d=f"M {arc_start_x} {arc_start_y} A {self.length} {self.length} 0 0 0 {arc_end_x} {arc_end_y}",
                        fill='none', 
                        stroke='#95a5a6', 
                        stroke_width=2, 
                        stroke_dasharray='5,3'

        )

        self.dwg.add(arc_path)


    def create_animated_pendulum(self,keyframes):
        #data filtering of keyframes via ";"

        angles_str = ';'.join(str(kf['angle']) for kf in keyframes)

        x_positions = ';'.join(
        str(self.pivot_x + self.length * math.sin(kf['angle'])) 
        for kf in keyframes
                                )
        
        y_positions = ';'.join(
        str(self.pivot_y + self.length * math.cos(kf['angle'])) 
        for kf in keyframes
                                
                                )
        
        key_times_str = ';'.join(kf['time_string'] for kf in keyframes)





        string = self.dwg.line(
                                start=(self.pivot_x, 
                                    self.pivot_y), 
                                end=(self.pivot_x, 
                                    self.pivot_y + self.length),
                                stroke='#7f8c8d', 
                                stroke_width=2
                                                )
        
        string.add(
            self.dwg.animate(
                            attributeName='x2', 
                            values=x_positions,
                            keyTimes=key_times_str, 
                            dur='4s', 
                            repeatCount='indefinite', 
                            fill='freeze'
                            )
                    )
        string.add(
            self.dwg.animate(
                            attributeName='y2', 
                            values=y_positions,
                            keyTimes=key_times_str, 
                            dur='4s', 
                            repeatCount='indefinite', 
                            fill='freeze'
                            )
                    )
        self.dwg.add(string)


        bob = self.dwg.circle(
            center = (
                self.pivot_x,
                self.pivot_y+self.length
                        ),
            r=25,
            fill='#e67e22', 
            stroke='#d35400', 
            stroke_width=2
        )

        bob.add(
            self.dwg.animate(
                attributeName='cx', 
                values=x_positions,
                keyTimes=key_times_str, 
                dur='4s', 
                repeatCount='indefinite', 
                fill='freeze'
                            )
        )

        bob.add(
            self.dwg.animate(
                attributeName='cy', 
                values=y_positions,
                keyTimes=key_times_str, 
                dur='4s', 
                repeatCount='indefinite', 
                fill='freeze'
                            )
        )

        self.dwg.add(bob)



