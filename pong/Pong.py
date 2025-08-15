# Importing Required Modules
import pygame
import sys
import random
import time

# initialize Pygame
pygame.init()

# Class for Particles
class particle:
    def __init__(self):
        self.list = []

    # Releasing Particles
    def emit(self):
        pos_x = ball.x + 10
        pos_y = ball.y + 10
        radie = 10
        particle = [[pos_x, pos_y], radie]
        self.list.append(particle)

    # Making Particles Shrink
    def update(self):
        self.remove()
        for particle in self.list:
            particle[1] -= 1.5
            pygame.draw.circle(screen, white, (particle[0][0], particle[0][1]), particle[1])

    # Removing Particles after they are too small
    def remove(self):
        part_list = [particle for particle in self.list if particle[1] > 0]
        self.list = part_list

    # Clearing Particle
    def delete(self):
        self.list = []


# Variables

# Window
Width = 667
Height = 375
screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("Ping Pong")
logo = pygame.image.load("Game Assets/logo.png")
pygame.display.set_icon(logo)

# Sounds
hover = pygame.mixer.Sound("Game Assets/select1.wav")
reflect = pygame.mixer.Sound("Game Assets/blip1.wav")

# Colors
white = (255, 255, 255)
grey = (125, 125, 125)

# Players
char = pygame.image.load('Game Assets/player1.png').convert_alpha()
char = pygame.transform.scale(char, (20, 120))
ball = pygame.Rect(172, 127, 20, 20)
player = char.get_rect(center = (637, 187))
opponent = char.get_rect(center =(30, 255))

# Fonts
text = pygame.font.Font("Game Assets/joystix monospace.ttf",16)
font = pygame.font.Font("Game Assets/joystix monospace.ttf",64)
font2 = pygame.font.Font("Game Assets/joystix monospace.ttf", 32)

# Text
name1 = text.render("ALPHA", True, white)
name2 = text.render("OMEGA", True, white)
display1 = font2.render("ALPHA WIN!!", True, white)
display2 = font2.render("OMEGA WIN!!", True, white)
display3 = font2.render("PERFECT WIN FOR ALPHA!!", True, white)
display4 = font2.render("PERFECT WIN FOR OMEGA!!", True, white)
back = text.render("Back(ESC)", True, white)
PAUSE = text.render("Pause (SPACE)", True, white)

# Extra Variables
clock = pygame.time.Clock()
then = time.time()
active = True
speed_ = 12
ball_y = speed_ * random.choice((1, -1))
ball_x = speed_ * random.choice((1, -1))
speed = 5
speeds = 7.5
player_speed = 0
oppo_speed = 0
play_score = 0
oppo_score = 0
particle = particle()

# Funtions
def ball_move():
    global ball_x, ball_y, play_score, oppo_score
    wide = char.get_width()
    high = char.get_height()

    if ball.top <= 0 or ball.bottom >= 375:
        ball_y *= -1
        reflect.play()

    if ball.left <= 0:
        play_score += 1
        restart()

    if ball.right >= 667:
        oppo_score += 1
        restart()

    if ball.colliderect(player):
        ball_x *= -1
        reflect.play()
        
    elif ball.colliderect(opponent):
        ball_x *= -1
        reflect.play()

def shake(obj):
    if obj.left <= 0:
        return True

    elif obj.right >= Width:
        return True

    else:
        return False

def move_player():
    if player.top <= 0:
        player.top = 0

    if player.bottom >= 375:
        player.bottom = 375

def a_i():
    if opponent.top <= 0:
        opponent.top = 0

    if opponent.bottom >= 375:
        opponent.bottom = 375

    if ball.top < opponent.top:
        opponent.y -= speeds

    if ball.bottom > opponent.bottom:
        opponent.y += speeds

def move_oppo():
    if opponent.top <= 0:
        opponent.top = 0

    if opponent.bottom >= 375:
        opponent.bottom = 375

def restart():
    global ball_x, ball_y
    ball.center = ((667/2, 335/2))
    ball_x *= random.choice((1, -1))
    ball_y *= random.choice((1, -1))

def dead():
    global play_score, oppo_score
    particle.delete()
    player.centery = Height/2
    opponent.centery = Height/2
    ball.center = (Width/2, Height/2)
    play_score = 0
    oppo_score = 0
    menu()

# Defining Main Menu
def menu():
    # Variables

    then = time.time()

    # Images
    img1 = pygame.image.load("Game Assets/Single2.png").convert_alpha()
    img2 = pygame.image.load("Game Assets/Multi2.png").convert_alpha()

    # Scaling
    img1 = pygame.transform.scale(img1, (175, 175))
    img2 = pygame.transform.scale(img2, (175, 175))

    # Rects
    part1 = img1.get_rect(center = (187, 187))
    part2 = img2.get_rect(center = (479, 187))

    # Using Boleans for Hovering Effect
    bolean = True

    # Mainloop
    while True:
        # FPS
        clock.tick(30)
        px, py = pygame.mouse.get_pos()
        click = False
        now = time.time()
        dt = now - then
        then = now

        # Event Handler
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True

        # Drawing on Window
        screen.fill(grey)
        screen.blit(img1, part1)
        screen.blit(img2, part2)

        # Hovering Effect
        if part1.collidepoint((px, py)) and click == False and bolean:
            hover.play()
            img1 = pygame.image.load("Game Assets/Single2.png").convert_alpha()
            img1 = pygame.transform.scale(img1, (200, 200))
            part1 = img1.get_rect(center = (187, 187))
            bolean = False

        # Hovering Effect
        elif part2.collidepoint((px, py)) and click == False and bolean:
            hover.play()
            img2 = pygame.image.load("Game Assets/Multi2.png").convert_alpha()
            img2 = pygame.transform.scale(img2, (200, 200))
            part2 = img2.get_rect(center = (479, 187))
            bolean = False
        
        # Hovering Effect
        elif part2.collidepoint((px, py)) == False and part1.collidepoint((px, py)) == False:
            img1 = pygame.image.load("Game Assets/Single2.png").convert_alpha()
            img1 = pygame.transform.scale(img1, (175, 175))
            part1 = img1.get_rect(center = (187, 187))
            img2 = pygame.image.load("Game Assets/Multi2.png").convert_alpha()
            img2 = pygame.transform.scale(img2, (175, 175))
            part2 = img2.get_rect(center = (479, 187))
            bolean = True

        # Going to Single Player Mode
        if part1.collidepoint((px, py)) and click:
            select()

        # Going to Multiplayer Mode
        elif part2.collidepoint((px, py)) and click:
            MP()

        # Updating Display of Window
        pygame.display.update()

# Defining Difficulty Selection Menu
def select():
    # Global Variables
    global speeds
    
    # Variables
    btn1 = pygame.image.load('Game Assets/home.png').convert_alpha()
    btn2 = pygame.image.load('Game Assets/home.png').convert_alpha()
    btn3 = pygame.image.load('Game Assets/home.png').convert_alpha()
    btn1 = pygame.transform.scale(btn1, (int(btn1.get_width() * 0.5), int(btn1.get_height() * 0.5)))
    btn2 = pygame.transform.scale(btn2, (int(btn2.get_width() * 0.5), int(btn2.get_height() * 0.5)))
    btn3 = pygame.transform.scale(btn3, (int(btn3.get_width() * 0.5), int(btn3.get_height() * 0.5)))
    button1 = btn1.get_rect(center = (Width/2, Height/2 - 80 + 30))
    button2 = btn2.get_rect(center = (Width/2, Height/2 + 30))
    button3 = btn3.get_rect(center = (Width/2, Height/2 + 80 + 30))
    sfx = True

    # Texts
    easy = font2.render('Easy', True, white)
    medium = font2.render('Medium', True, white)
    hard = font2.render('hard', True, white)
    difficult = font2.render('Select Difficulty', True, white)

    # MainLoop
    while True:

        # framerate
        clock.tick(80)
        # Variables
        px, py = pygame.mouse.get_pos()
        click = False

        # Event Handler
        for event in pygame.event.get():

            # Quit Game
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # Clicking function
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True

        # Hovering Effect
        if button1.collidepoint((px, py)) and click == False:
            btn1 = pygame.image.load('Game Assets/home.png').convert_alpha()
            btn1 = pygame.transform.scale(btn1, (int(btn1.get_width() * 0.6), int(btn1.get_height() * 0.6)))
            button1 = btn1.get_rect(center = (Width/2, Height/2 - 80 + 30))

            # Sound Effects
            if sfx:
                hover.play()
                sfx = False

        # Hovering Effect
        elif button2.collidepoint((px, py)) and click == False:
            btn2 = pygame.image.load('Game Assets/home.png').convert_alpha()
            btn2 = pygame.transform.scale(btn2, (int(btn2.get_width() * 0.6), int(btn2.get_height() * 0.6)))
            button2 = btn2.get_rect(center = (Width/2, Height/2 + 30))

            # Sound Effects
            if sfx:
                hover.play()
                sfx = False

        # Hovering Effect
        elif button3.collidepoint((px, py)) and click == False:
            btn3 = pygame.image.load('Game Assets/home.png').convert_alpha()
            btn3 = pygame.transform.scale(btn3, (int(btn3.get_width() * 0.6), int(btn3.get_height() * 0.6)))
            button3 = btn3.get_rect(center = (Width/2, Height/2 + 80 + 30))

            # Sound Effects
            if sfx:
                hover.play()
                sfx = False

        # Hovering Effect
        else:
            btn1 = pygame.image.load('Game Assets/home.png').convert_alpha()
            btn2 = pygame.image.load('Game Assets/home.png').convert_alpha()
            btn3 = pygame.image.load('Game Assets/home.png').convert_alpha()
            btn1 = pygame.transform.scale(btn1, (int(btn1.get_width() * 0.5), int(btn1.get_height() * 0.5)))
            btn2 = pygame.transform.scale(btn2, (int(btn2.get_width() * 0.5), int(btn2.get_height() * 0.5)))
            btn3 = pygame.transform.scale(btn3, (int(btn3.get_width() * 0.5), int(btn3.get_height() * 0.5)))
            button1 = btn1.get_rect(center = (Width/2, Height/2 - 80 + 30))
            button2 = btn2.get_rect(center = (Width/2, Height/2 + 30))
            button3 = btn3.get_rect(center = (Width/2, Height/2 + 80 + 30))
            sfx = True
        
        # Starting Game with Different Difficulties
        # Easy
        if button1.collidepoint((px, py)) and click:
            speeds = 6
            SP()
        
        # Medium
        elif button2.collidepoint((px, py)) and click:
            speeds = 8
            SP()
        
        # Hard
        elif button3.collidepoint((px, py)) and click:
            speeds = 12
            SP()

        # Displaying on screen
        
        # Displaying Buttons
        screen.fill(grey)
        screen.blit(btn1, button1)
        screen.blit(btn2, button2)
        screen.blit(btn3, button3)

        # Displaying Text
        screen.blit(easy, (273, 122))
        screen.blit(medium, (250, 202))
        screen.blit(hard, (273, 282))
        screen.blit(difficult, (Width/2 - difficult.get_width()/2, 60))

        # Updating Display    
        pygame.display.update()

# Defining Pause Menu
def pause():

    # Variables for Pause Menu
    resum = pygame.image.load('Game Assets/resume.png').convert_alpha()
    resum = pygame.transform.scale(resum, (int(resum.get_width() * 0.5), int(resum.get_height() * 0.5)))
    exi = pygame.image.load('Game Assets/Home.png').convert_alpha()
    exi = pygame.transform.scale(exi, (int(exi.get_width() * 0.5), int(exi.get_height() * 0.5)))
    resume = resum.get_rect(center = (Width/2, Height/2 - 60))
    exit = exi.get_rect(center = (Width/2, Height/2 + 60))
    home = font2.render("Home", True, white)
    game = font2.render("Resume", True, grey)
    title = font.render("Paused", True, white)
    run = True
    sfx = True

    # Running MainLoop for hover effect
    while run:

        # frameRate
        clock.tick(30)
        click = False

        # Displaying buttons on Screen
        screen.fill(grey)
        screen.blit(resum, resume)
        screen.blit(game, (Width/2 - game.get_width()/2, Height/2 - 60 - game.get_height()/2 + 30))
        screen.blit(exi, exit)
        screen.blit(home, (Width/2 - home.get_width()/2, Height/2 + 60 - home.get_height()/2 + 30))
        screen.blit(title, (Width/2 - title.get_width()/2, 30))
        px, py = pygame.mouse.get_pos()
        
        # Event Handler
        for event in pygame.event.get():
        
            # QUit Game
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
                # clicking effect
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True
        
        # Resuming the game
        if resume.collidepoint((px, py)) and click:
            run = False
        
        # Back to Main Menu
        elif exit.collidepoint((px, py)) and click:
            dead()
        
        # hover effect
        elif resume.collidepoint((px, py)) and click == False:
            resum = pygame.image.load('Game Assets/resume.png').convert_alpha()
            resum = pygame.transform.scale(resum, (int(resum.get_width() * 0.6), int(resum.get_height() * 0.6)))
            resume = resum.get_rect(center = (Width/2, Height/2 - 60 + 30))
        
            # sound effect
            if sfx:
                hover.play()
                sfx = False
        
        # hovering effect
        elif exit.collidepoint((px, py)) and click == False:
            exi = pygame.image.load('Game Assets/Home.png').convert_alpha()
            exi = pygame.transform.scale(exi, (int(exi.get_width() * 0.6), int(exi.get_height() * 0.6)))
            exit = exi.get_rect(center = (Width/2, Height/2 + 60 + 30))
        
            # sound effect
            if sfx:
                hover.play()
                sfx = False
        
        # Refreshing buttons
        else:
            resum = pygame.image.load('Game Assets/resume.png').convert_alpha()
            resum = pygame.transform.scale(resum, (int(resum.get_width() * 0.5), int(resum.get_height() * 0.5)))
            exi = pygame.image.load('Game Assets/Home.png').convert_alpha()
            exi = pygame.transform.scale(exi, (int(exi.get_width() * 0.5), int(exi.get_height() * 0.5)))
            resume = resum.get_rect(center = (Width/2, Height/2 - 60 + 30))
            exit = exi.get_rect(center = (Width/2, Height/2 + 60 + 30))
            sfx = True
        
        # Updating Display
        pygame.display.update()


# Defining Single Player Mode
def SP():
    # Global Variables
    global play_score, oppo_score, player_speed
    then = time.time()
    x = 0
    y = 0
    count = 0

    # Mainloop
    while True:
        # FPS
        clock.tick(30)
        now = time.time()
        dt = now - then
        then = now

        # Event Handler
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Moving Player
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    player_speed -= speed_

                if event.key == pygame.K_DOWN:
                    player_speed += speed_
                    
                # Pausing Game
                if event.key == pygame.K_SPACE and oppo_score < 9 and play_score < 9:
                    pause()
                
                # Restarting Game
                if event.key == pygame.K_SPACE and oppo_score > 9:
                    play_score = 0
                    oppo_score = 0
                
                # Restarting Game
                if event.key == pygame.K_SPACE and play_score > 9:
                    oppo_score = 0
                    play_score = 0

                # Back to Main Menu
                if event.key == pygame.K_ESCAPE and play_score > 9:
                    dead()
                
                # Back to Main Menu
                if event.key == pygame.K_ESCAPE and oppo_score > 9:
                    dead()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    player_speed += speed_

                if event.key == pygame.K_DOWN:
                    player_speed -= speed_


        # Display Victory text
        display_1 = font.render("You Won!!", True, white)
        display_2 = font.render("You Lose!!", True, white)
        display_3 = font.render("Perfect!!", True, white)
        
        if play_score < 10 and oppo_score < 10:
            ball.x += ball_x
            ball.y += ball_y
            player.y += player_speed
            ball_move()
            move_player()
            a_i()
            boolean = shake(ball)
            if boolean == True:
                count = 10
                print(count)
        
        # Coloring Window of Game
        screen.fill(grey)
        score_play = text.render(f"{play_score}", True, white)
        score_oppo = text.render(f"{oppo_score}", True, white)
        rest = text.render("Press SPACE To Restart,", True, white)
        
        # Screen shaking
        if count > 0:
            x = random.randint(-3, 3)
            y = random.randint(-3, 3)
            count -= 1
        else:
            x = 0
            y = 0
        
        # Displaying Both Players and Ball
        screen.blit(score_play, (366 + x, 20 + y))
        screen.blit(score_oppo, (300 + x, 20 + y))
        screen.blit(char, player)
        screen.blit(char, opponent)
        pygame.draw.ellipse(screen, white, ball)
        particle.update()
        particle.emit()

        # Displaying Text for Victory
        if play_score >= 10 and oppo_score > 0:
            screen.blit(display_1, (Width/2 - display_1.get_width()/2, 167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))

        # Displaying Text for Losing
        elif oppo_score >= 10:
            screen.blit(display_2, (Width/2 - display_2.get_width()/2, 167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))

        # Displaying Text for Perfect Win
        elif play_score >= 10 and oppo_score == 0:
            screen.blit(display_3, (Width/2 - display_3.get_width()/2, 167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))
        
        # Displaying Text for Playing condition
        else:
            screen.blit(PAUSE, (Width/2 - PAUSE.get_width()/2 + x, Height - PAUSE.get_height() + y))

        # Drawing Middle Line And Updating Window
        pygame.draw.aaline(screen, white, (333, 0), (333, 375))
        pygame.display.update()



# Defining Multi Player Mode
def MP():
    # Global Variables
    global play_score, oppo_score, player_speed, oppo_speed
    then = time.time()

    # Mainloop
    while True:
        # FPS
        clock.tick(30)
        now = time.time()
        dt = now - then
        then = now
        # Event Handler
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Moving Player 1 and Player 2 Both
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    player_speed -= speed_

                if event.key == pygame.K_DOWN:
                    player_speed += speed_

                if event.key == pygame.K_w:
                    oppo_speed -= speed_

                if event.key == pygame.K_s:
                    oppo_speed += speed_

                # Restarting Game
                if event.key == pygame.K_SPACE and play_score > 9:
                    play_score = 0
                    oppo_score = 0

                # Restarting Game
                if event.key == pygame.K_SPACE and oppo_score > 9:
                    play_score = 0
                    oppo_score = 0
                
                # Pausing Game
                if event.key == pygame.K_SPACE and play_score < 9 and oppo_score < 9:
                    pause()

                # Back to Menu
                if event.key == pygame.K_ESCAPE and play_score > 9:
                    dead()

                # Back to Menu
                elif event.key == pygame.K_ESCAPE and oppo_score > 9:
                    dead()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    player_speed += speed_

                if event.key == pygame.K_DOWN:
                    player_speed -= speed_

                if event.key == pygame.K_w:
                    oppo_speed += speed_

                if event.key == pygame.K_s:
                    oppo_speed -= speed_

        if play_score < 10 and oppo_score < 10:
            ball.x += ball_x
            ball.y += ball_y
            player.y += player_speed
            opponent.y += oppo_speed
            ball_move()
            move_player()
            move_oppo()

        # Fill Game Window
        screen.fill(grey)
        score_1 = text.render(f"{play_score}", True, white)
        score_2 = text.render(f"{oppo_score}", True, white)
        rest = text.render("Press SPACE To Restart,", True, white)

        # Display Players on Screen
        screen.blit(score_1, (366, 20))
        screen.blit(score_2, (300, 20))
        screen.blit(char, player)
        screen.blit(char, opponent)
        particle.update()
        particle.emit()

        # Display Text for Player 1 Win
        if play_score == 10 and oppo_score > 0 :
            screen.blit(display1, (Width/2 - display1.get_width()/2, 167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))

        # Display Text for Player 2 Win
        elif oppo_score == 10 and play_score > 0:
            screen.blit(display2, (Width/2 - display2.get_width()/2, 167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))

        # Display text for Player 1 Perfect Win
        elif play_score == 10 and oppo_score == 0:
            screen.blit(display3, (Width/2 - display3.get_width()/2, 167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))

        # Display Text for Player 2 Perfect Win
        elif oppo_score == 10 and play_score == 0:
            screen.blit(display4, (Width/2 - display4.get_width()/2 ,167))
            screen.blit(rest, (Width/2 - rest.get_width()/2, 320))
            screen.blit(back, (Width/2 - back.get_width()/2, Height - back.get_height()))
        
        # Dispalaying Text for Playing Condition
        else:
            screen.blit(PAUSE, (Width/2 - PAUSE.get_width()/2, Height - PAUSE.get_height()))

        # Dsipaly Player Name Ball and Middle Line
        screen.blit(name2, (20, 20))
        screen.blit(name1, (550 ,20))
        pygame.draw.ellipse(screen, white, ball)
        pygame.draw.aaline(screen, white, (333, 0), (333, 375))

        # Update Window
        pygame.display.update()


menu()
