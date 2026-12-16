from linalg import Vec2
import math
class Ship:
    def __init__(self,pos,vel):
        self.pos = pos
        self.vel = vel
        self.angle = 0
        self.shape = [Vec2(0.6, 0), Vec2(-0.4, 0.35),
                     Vec2(-0.15, 0), Vec2(-0.4, -0.35)]
    def update(self,dt):
        self.pos = self.pos + self.vel * dt
        if self.vel.norm() > 0:
            self.angle = math.atan2(self.vel.y, self.vel.x)
