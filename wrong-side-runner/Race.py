# Importing Required Libraries
import pygame
import sys
import random
import time

# Initialzing Pygame
pygame.init()


# Classes for OOP (Object oriented Programming)

# Class for Main Player
class CarPlayer:
    def __init__(self):
        img = pygame.image.load('Assets/RedCar.png')
        self.image = pygame.transform.scale(img, (int(img.get_width() * 0.75), int(img.get_height() * 0.75)))
        self.rect = self.image.get_rect()
        self.rect.x = width/2 - self.image.get_width()/2
        self.rect.y = height - self.image.get_height()
        
    # Updating its Position every Frame
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += 5 * dt * speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= 5 * dt * speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += 5 * dt * speed
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= 5 * dt * speed
        if self.rect.y >= height - self.image.get_height():
            self.rect.y = height - self.image.get_height()
        if self.rect.y <= 0:
            self.rect.y = 0
        if self.rect.x >= width - self.image.get_width() - 20:
            self.rect.x = width - self.image.get_width() - 20
        if self.rect.x <= 20:
            self.rect.x = 20
        screen.blit(self.image, self.rect)

# Class for Particle Smoke Effect
class particle:
    def __init__(self):
        self.list = []

    # Releasing Particles
    def emit(self, x, y):
        pos_x = x
        pos_y = y
        radie = 10
        x_vel = random.randint(-2, 2)
        particle = [[pos_x, pos_y], radie, x_vel]
        self.list.append(particle)

    # Making Particles Move and Shrink
    def update(self):
        self.remove()
        for particle in self.list:
            particle[1] -= 0.2
            particle[0][0] -= particle[2]
            particle[0][1] -= 4
            pygame.draw.circle(screen, (35, 35, 35), (particle[0][0], particle[0][1]), particle[1])

    # Removing Particles after they are too small
    def remove(self):
        part_list = [particle for particle in self.list if particle[1] > 0]
        self.list = part_list

    # Clearing Particle
    def delete(self):
        self.list = []


# Functions

# Dispalying Background
def roadDisplay():
    global val
    val += 5 * dt * speed
    if val >= height:
        val = 0
    screen.blit(road, (0, val))
    screen.blit(road, (0, val - height))

# Spawning Enemies
def add_enemy():
    pos_x = random.choice(x_pos)
    enemy = random.choice(enemylist)
    ene_rect = enemy.get_rect(topleft = (pos_x, -71))
    rect = pygame.Rect(0, ene_rect.y, width, 1)
    enem = (enemy, ene_rect, rect)
    return enem

# Updating Enemies Position
def enemies(list):
    global score
    for obj in list:
        if obj[0] == demo:
            obj[1].y += 12 * dt * speed
            obj[2].y += 12 * dt * speed
        else:
            obj[1].y += 8 * dt * speed
            obj[2].y += 8 * dt * speed
        if obj[1].y >= height:
            list.remove(obj)
            score += 1
        screen.blit(obj[0], obj[1])
    return list

# Detecting Collisions
def collision(list):
    smoke.delete()
    for obj in list:
        if car.rect.colliderect(obj[1]):
            explode.play()
            pygame.mixer.music.stop()
            return False
    else:
        return True


# Variables

# Displaying Game Window
width = 384
height = 512
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('F1 Race')
pygame.display.set_icon(pygame.image.load('Assets/RedCar.png'))

# Loading Graphics and Sound
enemylist = []
EnemyList = []
road = pygame.transform.scale(pygame.image.load('Assets/lane3.png'), (width, height))
demo = pygame.image.load('Assets/vehicle1.png')
demo = pygame.transform.scale(demo, (int(demo.get_width() * 0.5), int(demo.get_height() * 0.5)))
enemylist.append(demo)
hover = pygame.mixer.Sound('Assets/hover.wav')
explode = pygame.mixer.Sound('Assets/collide.wav')
pygame.mixer.music.load('Assets/Track99.wav')
for num in range(2, 4):
    img = pygame.image.load(f'Assets/vehicle{num}.png')
    img = pygame.transform.scale(img, (int(img.get_width() * 2), int(img.get_height() * 2)))
    enemylist.append(img)

# Event for Spawning Enemies
tm = 1000
ADD = pygame.USEREVENT
pygame.time.set_timer(ADD, (tm))

# Extra
clock = pygame.time.Clock()
score = 0
x_pos = [32, 105, 178, 250, 325]
collide = True
val = 0
smoke = particle()
speed = 1
font = pygame.font.Font('freesansbold.ttf', 32)


# Menus

# Main Menu
def menu():

    # Global Variables
    global dt, speed

    # Local Variables
    then = time.time()
    btn = pygame.transform.scale(pygame.image.load("Assets/play.png"), (120, 60))
    btn2 = pygame.transform.scale(pygame.image.load("Assets/quit.png"), (120, 60))
    title = pygame.image.load("Assets/Front.png")
    title = pygame.transform.scale(title, (int(title.get_width() * 0.8), int(title.get_height() * 0.8)))
    button1 = btn.get_rect(center = (width/2, height/2 - 40))
    button2 = btn2.get_rect(center = (width/2, height/2 + 80))
    sfx = True

    # Main Loop
    while True:
        clock.tick(30)
        now = time.time()
        dt = (now - then) * 30
        then = now
        click = False
        px, py = pygame.mouse.get_pos()

        # Displaying Background
        roadDisplay()

        # Displaying Buttons
        screen.blit(btn, button1)
        screen.blit(btn2, button2)
        screen.blit(title, (width/2 - title.get_width()/2, 20))

        # Event Handler
        for event in pygame.event.get():

            # Closing Game
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Clicking Function
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True

        # Starting Game
        if button1.collidepoint((px, py)) and click:
            play()

        # CLosing Game
        if button2.collidepoint((px, py)) and click:
            pygame.quit()
            sys.exit()

        # Hovering Button Effect
        if button1.collidepoint((px, py)) and click == False:
            btn = pygame.transform.scale(pygame.image.load("Assets/play.png"), (140, 70))
            button1 = btn.get_rect(center = (width/2, height/2 - 40))
            if sfx:
                hover.play()
                sfx = False

        # Hovering Button Effect
        elif button2.collidepoint((px, py)) and click == False:
            btn2 = pygame.transform.scale(pygame.image.load("Assets/quit.png"), (140, 70))
            button2 = btn2.get_rect(center = (width/2, height/2 + 80))
            if sfx:
                hover.play()
                sfx = False

        # Hovering Button Effect
        else:
            btn = pygame.transform.scale(pygame.image.load("Assets/play.png"), (120, 60))
            btn2 = pygame.transform.scale(pygame.image.load("Assets/quit.png"), (120, 60))
            button1 = btn.get_rect(center = (width/2, height/2 - 40))
            button2 = btn2.get_rect(center = (width/2, height/2 + 80))
            sfx = True

        # Updating Display
        pygame.display.update()


# Menu to display when Paused 
def pause():

    # Global Variables
    global dt, speed

    # Local Variables
    then = time.time()
    run = True
    btn1 = pygame.transform.scale(pygame.image.load('Assets/resume.png'), (120, 60))
    btn2 = pygame.transform.scale(pygame.image.load('Assets/restart.png'), (120, 60))
    btn3 = pygame.transform.scale(pygame.image.load('Assets/exit.png'), (120, 60))
    button1 = btn1.get_rect(center = (width/2, height/2 - 100))
    button2 = btn2.get_rect(center = (width/2, height/2))
    button3 = btn3.get_rect(center = (width/2, height/2 + 100))
    sfx = True

    # Main Loop
    while run:
        clock.tick(30)
        click = False
        px, py = pygame.mouse.get_pos()
        now = time.time()
        dt = (now - then) * 30
        then = now

        # Displaying Background
        roadDisplay()

        # Displaying Buttons
        screen.blit(btn1, button1)
        screen.blit(btn2, button2)
        screen.blit(btn3, button3)

        # Event Handler
        for event in pygame.event.get():

            # Closing Game
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            # Clicking Function

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True

        # Hovering Button Effect
        if button1.collidepoint((px, py)) and click == False:
            btn1 = pygame.transform.scale(pygame.image.load('Assets/resume.png'), (140, 70))
            button1 = btn1.get_rect(center = (width/2, height/2 - 100))
            if sfx:
                hover.play()
                sfx = False

        # Hovering Button Effect
        elif button2.collidepoint((px, py)) and click == False:
            btn2 = pygame.transform.scale(pygame.image.load('Assets/restart.png'), (140, 70))
            button2 = btn2.get_rect(center = (width/2, height/2))
            if sfx:
                hover.play()
                sfx = False

        # Hovering Button Effect
        elif button3.collidepoint((px, py)) and click == False:
            btn3 = pygame.transform.scale(pygame.image.load('Assets/exit.png'), (140, 70))
            button3 = btn3.get_rect(center = (width/2, height/2 + 100))
            if sfx:
                hover.play()
                sfx = False

        # Hovering Button Effect
        else:
            btn1 = pygame.transform.scale(pygame.image.load('Assets/resume.png'), (120, 60))
            button1 = btn1.get_rect(center = (width/2, height/2 - 100))
            btn2 = pygame.transform.scale(pygame.image.load('Assets/restart.png'), (120, 60))
            button2 = btn2.get_rect(center = (width/2, height/2))
            btn3 = pygame.transform.scale(pygame.image.load('Assets/exit.png'), (120, 60))
            button3 = btn3.get_rect(center = (width/2, height/2 + 100))
            sfx = True

        # Resuming Game
        if button1.collidepoint((px, py)) and click:
            pygame.mixer.music.play(-1)
            run = False

        # Restarting Game
        if button2.collidepoint((px, py)) and click:
            play()

        # Going Back to Main Menu
        if button3.collidepoint((px, py)) and click:
            menu()

        # Updating Display
        pygame.display.update()


# Game Function
def play():

    # Global Variables
    global dt, speed, car, score

    # Local Variables
    then = time.time()
    restart = font.render('Press "R" to Restart', True, (255, 255, 255))
    btn = pygame.transform.scale(pygame.image.load('Assets/pause.png'), (32, 32))
    button = btn.get_rect(topright = (width - 30, 30))
    game_active = True
    car = CarPlayer()
    tm = 1000
    EnemyList = []
    speed = 1
    score = 0
    counter = 0
    pygame.mixer.music.play(-1)

    # Main Loop
    while True:
        clock.tick(30)

        # Setting up Delta Time
        now = time.time()
        dt = (now - then) * 30
        then = now
        SCORE = font.render(f'Score : {score}', True, (255, 255, 255))
        click = False
        px, py = pygame.mouse.get_pos()

        # Updating Game Window when alive
        if game_active:
            game_active = collision(EnemyList)
            roadDisplay()
            car.update()
            enemies(EnemyList)
            screen.blit(SCORE, (width/2 - SCORE.get_width()/2, 20))
            screen.blit(btn, button)

        # Updating Game Window when Dead
        else:
            counter += 1
            screen.blit(pygame.image.load('Assets/menu.png'), (0, 0))
            screen.blit(pygame.transform.scale2x(pygame.image.load('Assets/damage.png')), (width/2 - 100, height/2 - 160))
            screen.blit(SCORE, (width/2 - SCORE.get_width()/2, 250))
            screen.blit(restart, (width/2 - restart.get_width()/2, 350))

            # Smoke Particle Effect
            if counter >= 3:
                smoke.emit(width/2 - 50, height/2 - 100)
                counter = 0
            smoke.update()

        # Event Handler
        for ev in pygame.event.get():

            # Closing Game
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Spawning Enemies and Speeding Game up
            if ev.type == ADD:
                EnemyList.append(add_enemy())
                tm -= 1
                if tm <= 50:
                    tm = 50
                pygame.time.set_timer(ADD, (tm))
                speed += 0.02

            # Restarting Game
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_r and game_active == False:
                    EnemyList.clear()
                    game_active = True
                    speed = 1
                    score = 0
                    tm = 1000
                    car = CarPlayer()
                    pygame.mixer.music.play(-1)

            # Clicking Function
            if ev.type == pygame.MOUSEBUTTONDOWN:
                if ev.button == 1:
                    click = True

        # Pausing Game
        if button.collidepoint((px, py)) and click:
            pygame.mixer.music.stop()
            pause()

        # Updating Display
        pygame.display.update()


menu()
