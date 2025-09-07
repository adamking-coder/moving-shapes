import pygame,sys

pygame.init()

screen = pygame.display.set_mode((600,400))
pygame.display.set_caption("moving shapes")

x,y = 250,200
clock= pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: x-=5
    if keys[pygame.K_RIGHT]: x+=5
    if keys[pygame.K_UP]: y -=5
    if keys[pygame.K_DOWN]: y +=5

    screen.fill((0,0,0))
    pygame.draw.circle(screen,(100,0,219),(x,y),30)
    pygame.display.flip()
    clock.tick(30)

