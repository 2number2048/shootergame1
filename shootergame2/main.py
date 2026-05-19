# ...existing code.
# ...existing code...
from pygame import *
from random import randint

window_width = 1250
window_height = 500
window = display.set_mode((window_width, window_height))
display.set_caption("Space Shooter")
background = transform.scale(image.load("spacebackground123.jpg"), (1250, 500))

font.init()
myFont = font.Font(None, 50)
titleFont = font.Font(None, 80)             
win = myFont.render('YOU WON!', True, (0, 215, 0))
lose = myFont.render('YOU LOST!', True, (215, 0, 0))

score = 0
lost = 0
#window.blit(background, (0, 0))
              
run = True
FPS = 60
clock = time.Clock()
finish = False

# small start screen variables
show_start = True                                  
start_title = titleFont.render("SPACE SHOOTER", True, (255, 255, 255)) 
start_instr = myFont.render("Press ENTER / SPACE / Click to start", True, (200, 200, 200))  

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed          
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.x > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.x < window_width - 80:
            self.rect.y += self.speed
        if keys[K_w] and self.rect.x > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.x < window_width - 80:
            self.rect.y += self.speed
    def shoot(self):
        bullet = Bullet('bullet.png', self.rect.right, self.rect.centery, 20, 10, 15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.x -= self.speed
        global lost
        if self.rect.x == 0:
            self.rect.y = randint(50, 450)
            self.rect.x = 700
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.x += self.speed
        if self.rect.y == 0:
            self.kill()

rocket = Player('rocket.png', 50, window_height - 100, 100, 80, 10)

enemies = sprite.Group()
for i in range(1, 25):
    enemy = Enemy('ufo.png', window_width, randint(100, 450), 80, 50, randint(2, 5))
    enemies.add(enemy)


bullets = sprite.Group()

def restart_game():
    global score, lost, finish, enemies, bullets, rocket
    score = 0
    lost = 0
    finish = False
    
    rocket.rect.x = 50
    rocket.rect.y = window_height - 100

    bullets.empty()
    enemies.empty()
    
    for i in range(1, 25):
        enemy = Enemy('ufo.png', window_width, randint(100, 450), 80, 50, randint(2, 5))
        enemies.add(enemy)

# Starting screen loop

while show_start and run:
    for e in event.get():
        if e.type == QUIT:
            run = False
            show_start = False
        if e.type == KEYDOWN:
            if e.key == K_RETURN or e.key == K_SPACE:
                show_start = False
        if e.type == MOUSEBUTTONDOWN:
            show_start = False

    window.blit(background, (0, 0))
    window.blit(start_title, (window_width//2 - start_title.get_width()//2, 140))
    window.blit(start_instr, (window_width//2 - start_instr.get_width()//2, 260))
    display.update()
    clock.tick(FPS)

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                rocket.shoot()
            if e.key == K_r and finish:
                restart_game()
            if e.key == K_q and finish:
                run = False
        if e.type == MOUSEBUTTONDOWN and finish:
            # left click to retry, right click to quit
            if e.button == 1:
                restart_game()
            elif e.button == 3:
                run = False
    
    if not finish:
        window.blit(background, (0, 0))
        game_score = myFont.render("Score: "+str(score), 1, (255, 255, 255))
        game_missed = myFont.render("Missed "+str(lost), 1, (255, 255, 255))
        window.blit(game_score, (10, 20))
        window.blit(game_missed, (10, 55))
        rocket.update()
        enemies.update()
        bullets.update()

        rocket.reset()
        enemies.draw(window)
        bullets.draw(window)
        collision_e_b = sprite.groupcollide(enemies, bullets, True, True)
        collision_e_r = sprite.spritecollide(rocket, enemies, False)
        for collision in collision_e_b:
            score += 1
            enemy = Enemy('ufo.png', window_width, randint(100, 400), 80, 50, randint(2, 5))
            enemies.add(enemy)
        if collision_e_r:
            finish = True
            window.blit(lose, (270, 225))
        if score > 50:
            finish = True
            window.blit(win, (270, 225))
    else:
        # finish screen: show result + retry instructions
        window.blit(background, (0, 0))
        if score > 50:
            window.blit(win, (window_width//2 - win.get_width()//2, 200))
        else:
            window.blit(lose, (window_width//2 - lose.get_width()//2, 200))
        instr = myFont.render("Press R to Retry  •  Q to Quit  •  Click left to Retry", True, (200, 200, 200))
        window.blit(instr, (window_width//2 - instr.get_width()//2, 280))

    display.update()
    clock.tick(FPS)
# ...existing code...
 