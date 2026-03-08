import pygame
pygame.init()
window = pygame.display.set_mode((400,400))
window.fill((255,255,255))
CYAN = (102,255,255)
pygame.draw.circle(window,CYAN,(300,300),50)
pygame.draw.circle(window,CYAN,(100,100),50,3)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()