import pygame 
pygame.init()
screen=pygame.display.set_mode((500,500))
done=False
clock=pygame.time.Clock()
while not done:
    for event in pygame.event.get():

        if event.type==pygame.QUIT:

            done=True


            pygame.quit()

    pygame.display.flip()

    clock.tick(30)

