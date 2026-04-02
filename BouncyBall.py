import pygame,random,time,pyautogui
clrs=["Red","Green","Blue","Yellow","Purple","Orange","Pink","Magenta","Black","Cyan"]
w,h=pyautogui.size()
pygame.init()
screen=pygame.display.set_mode((w,h))
gravity=2000
class Ball():
    def __init__(self,x,y,r):
        self.x=x
        self.y=y
        self.r=r
        self.vx=200
        self.vy=0
        self.clr=random.choice(clrs)
    def draw(self):
        pygame.draw.circle(screen,self.clr,(self.x,self.y),self.r)

    def update(self,dt):
         print(dt)
         uy=b1.vy
         b1.vy+=gravity*dt
         b1.y+=(uy+b1.vy)*0.5*dt
         

b1=Ball(900,500,100)
while True:
    b1.draw()
    pygame.display.update()
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            pygame.quit()
        if i.type==pygame.KEYDOWN:
            if i.key==pygame.K_SPACE:
                b1.vy=-500