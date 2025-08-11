from pygame import *

screenwidth = 800
screenheight = 400

fps = 60

game_on = True

window = display.set_mode((screenwidth, screenheight))
display.set_caption('Ping Pong Game')

background = transform.scale(
    image.load('tabletennis.jpg'),
    (screenwidth, screenheight)
)

mixer.init()
mixer.music.load('musicbg.ogg')
mixer.music.play()

clock = time.Clock()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, speed, width, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.rect = self.image.get_rect()
        self.speed = speed
        self.rect.x = player_x
        self.rect.y = player_y
        self.width = width
        self.height = height

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_right(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > self.speed:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < screenheight - self.height:
            self.rect.y += self.speed
    def update_left(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > self.speed:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < screenheight - self.height:
            self.rect.y += self.speed

p1 = Player('p1.png', 10, 10, 10, 55, 100)
p2 = Player('p2.png', 700, 10, 10, 100, 100)
ball = GameSprite('ball.png', 400, 200, 10, 50, 50)

speed_x = 3
speed_y = 3

while game_on:

    for e in event.get():
        if e.type == QUIT:
            game_on = False

    window.blit(background, (0, 0))
    p1.reset()
    p2.reset()
    ball.reset()

    p1.update_left()
    p2.update_right()
    ball.update()
    ball.rect.x += speed_x
    ball.rect.y += speed_y




    display.update()
    clock.tick(fps)