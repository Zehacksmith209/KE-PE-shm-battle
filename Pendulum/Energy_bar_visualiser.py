import svgwrite
import math

class EnergyBarsVisualizer:
    """Creates and animates the energy bars"""
    
    def __init__(self, dwg, start_x=200, bar_width=300):
        self.dwg = dwg
        self.start_x = start_x
        self.bar_width = bar_width


    def draw_title(self):
        self.dwg.add(self.dwg.text(
            'Energy Distribution', 
            insert=(self.start_x, 
                    400), 
            class_='title'
                                    )
                    )
    def create_animated_bars(self,keyframes):
        ke_values_str = ';'.join(str(kf['ke_scaled']) for kf in keyframes)
        pe_values_str = ';'.join(str(kf['pe_scaled']) for kf in keyframes)
        key_times_str = ';'.join(kf['time_string'] for kf in keyframes)


        # KINETIC ENERGY BAR

        self.dwg.add(self.dwg.text('Kinetic Energy', 
                                   insert=(self.start_x, 
                                           430), 
                                   class_='text'))
        


        self.dwg.add(self.dwg.rect(
                                    insert=(self.start_x, 
                                            440), 
                                    size=(self.bar_width, 
                                          25), 
                                    class_='bar-bg'
        ))

        ke_bar = self.dwg.rect(
            insert=(self.start_x, 
                    440), 
            size=(0, 
                  25), 
            class_='ke-bar'
        )
        ke_bar.add(self.dwg.animate(
            attributeName='width', 
            values=ke_values_str,
            keyTimes=key_times_str, 
            dur='4s',
            repeatCount='indefinite', 
            fill='freeze'
        ))


        self.dwg.add(ke_bar)


        # Potential Energy Bar

        self.dwg.add(self.dwg.text('Potential Energy', 
                                   insert=(self.start_x, 
                                           480), 
                                   class_='text'))
        


        self.dwg.add(self.dwg.rect(
                                    insert=(self.start_x, 
                                            480), 
                                    size=(self.bar_width, 
                                          25), 
                                    class_='bar-bg'
        ))

        pe_bar = self.dwg.rect(
            insert=(self.start_x, 
                    480), 
            size=(0, 
                  25), 
            class_='pe-bar'
        )
        pe_bar.add(self.dwg.animate(
            attributeName='width', 
            values=pe_values_str,
            keyTimes=key_times_str, 
            dur='4s',
            repeatCount='indefinite', 
            fill='freeze'
        ))


        self.dwg.add(pe_bar)

        # Total Energy Line


        self.dwg.add(self.dwg.line(
                                start=(self.start_x, 
                                       550), 
                                end=(self.start_x + self.bar_width, 
                                     550),
                                stroke='#27ae60', 
                                stroke_width=2, 
                                stroke_dasharray='5,5'
        ))

        total_energy= self.dwg.text(
            'Total Energy (Constant)', 
            insert=(self.start_x, 
                    570),
            class_='text', 
            fill='#27ae60'
        )

        self.dwg.add(total_energy)