import pygame
pygame.init()
screen=pygame.display.set_mode((700,500))
done=False
pygame.display.set_caption("MY first game")

backgroundimage=pygame.transform.scale(pygame.image.load("background.jpg").convert(),(700,500))

characterimage=pygame.transform.scale(pygame.image.load("image.png").convert_alpha(),(200,200))
cr=characterimage.get_rect(center=(350,210))
clock=pygame.time.Clock()

while not done:

    for event in pygame.event.get():

        if event.type==pygame.QUIT:

            done=True

            pygame.quit()
    screen.blit(backgroundimage,(0,0))
    screen.blit(characterimage,cr)
    pygame.display.flip()

    clock.tick(30)


    



