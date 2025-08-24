import pygame 
pygame.init()
width= 500
height=620
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("Hello im a dog")
bg=pygame.transform.scale(pygame.image.load("bg.jpg").convert(),(width,height))
dog=pygame.transform.scale(pygame.image.load("dog.png").convert_alpha(),(300,200))
dogrect=dog.get_rect(center=(width//2,height/2-40))
text=pygame.font.Font(None,36).render("hello",True,pygame.Color("blue"))
textrect=text.get_rect(center=(width//2,height/2+140))
clock=pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            pygame.quit()
    screen.blit(bg,(0,0))
    screen.blit(dog,dogrect)
    screen.blit(text,textrect)
    pygame.display.flip()
    clock.tick(90)