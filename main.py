import pygame, random, sys          #Brings in tools to make the game.

#Starts up pygame so it works.

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))       #Makes a window 800×600.

 #Gives the window a title.clock controls how fast the game runs.   
pygame.display.set_caption("Shooter Game")
clock = pygame.time.Clock()

# Colors
WHITE, BLACK, RED, BLUE, GREEN = (255,255,255),(0,0,0),(255,0,0),(0,0,255),(0,255,0)

# Player
player_x, player_y = WIDTH//2, HEIGHT-60
PLAYER_SPEED = 10
player_lives = 100
player_bullets = []

# Enemies
wave = 1
enemy_count = 10
enemies = []
enemy_bullets = []
enemy_speed = 1

font = pygame.font.SysFont(None,36)
                                           #Creates enemy_count enemies.

#Random x = sideways position.Random y = starts off-screen above.
def spawn_enemies():
    global enemies
    enemies = [[random.randint(0, WIDTH-40), random.randint(-1500,0)] for _ in range(enemy_count)]       #def means make it more oganised

spawn_enemies()

while True:                 #makes an infernite loop
    screen.fill(BLACK)  # simple background             Clears the screen each frame.

    for event in pygame.event.get():   #loop used to iterate over a sequence of items.
        if event.type == pygame.QUIT: pygame.quit(); sys.exit() #Lets the player close the window.

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x-PLAYER_SPEED>0: player_x-=PLAYER_SPEED
    if keys[pygame.K_RIGHT] and player_x+PLAYER_SPEED+50<WIDTH: player_x+=PLAYER_SPEED
    if keys[pygame.K_SPACE] and len(player_bullets)<5: player_bullets.append([player_x+20, player_y])

    # Player bullets
    for b in player_bullets: b[1]-=10; pygame.draw.rect(screen, BLUE, (*b,10,20))
    player_bullets = [b for b in player_bullets if b[1]>0]

    # Enemies
    for e in enemies:
        e[1]+=enemy_speed; pygame.draw.rect(screen, RED, (*e,40,40))
        if random.randint(1,100)<2: enemy_bullets.append([e[0]+15,e[1]+40])  

    # Enemy bullets
    for eb in enemy_bullets: eb[1]+=5; pygame.draw.rect(screen, GREEN, (*eb,10,20))
    enemy_bullets = [eb for eb in enemy_bullets if eb[1]<HEIGHT]

    # Collisions
    for b in player_bullets:
        for e in enemies:
            if b[0]<e[0]+40 and b[0]+10>e[0] and b[1]<e[1]+40 and b[1]+20>e[1]:  #executes a block of code if its condition is True 
                enemies.remove(e); player_bullets.remove(b); break

    for eb in enemy_bullets:
        if eb[0]<player_x+50 and eb[0]+10>player_x and eb[1]<player_y+50 and eb[1]+20>player_y:
            enemy_bullets.remove(eb); player_lives-=1

    pygame.draw.rect(screen, BLUE, (player_x, player_y, 50,50))
    screen.blit(font.render(f"Lives: {player_lives}  Wave: {wave}",True,WHITE),(10,10))

    # Wave complete
    if not enemies: wave+=1; enemy_count+=10; spawn_enemies()

    # Game over
    if player_lives<=0:
        screen.blit(font.render("Game Over!",True,RED),(WIDTH//2-100,HEIGHT//2))
        pygame.display.flip(); pygame.time.delay(3000); pygame.quit(); sys.exit()

    pygame.display.flip()
    clock.tick(60)
