import svgwrite
import math

class PendulumPhysics:
    #these are all constatnts for the pendulum, we can change them to see how it affects the motion
    def __init__(self, length=250,mass=1.0,g=9.81,max_angle=30):
        self.length = length
        self.mass=mass
        self.g=g
        self.max_angle=math.radians(max_angle) #convert to radians
        self.max_height=self.length*(1-math.cos(self.max_angle)) #max height from vertical
        self.max_PE=self.mass*self.g*self.max_height #max potential energy
        self.max_KE=self.max_PE #max kinetic energy at lowest point
    

    def calculate_angle(self, time ):
        theta = self.max_angle * math.sin(2* math.pi*time)
        return theta
    

    def calculate_energies(self,angle):
        height = self.length*(1 - math.cos(angle))
        pe = self.mass * self.g * height
        ke = self.max_PE-pe
        return pe,ke
    


    def generate_keyframes(self,num_frames=20, width=300):

        keyframes = []

        for i in range(num_frames+1):
            time = i/num_frames

            angle = self.calculate_angle(time)
            pe,ke=self.calculate_energies(angle)

            keyframes.append(
                {
                    "time":time,
                    "time_string":f"{time:.2f}",
                    "angle":angle,
                    "ke":ke,
                    "pe":pe,
                    "ke_scaled":int((ke / self.max_KE) * width),
                    "pe_scaled":int((pe / self.max_PE) * width)
                }
            )

        return keyframes
