import pygame
import random
import time

pygame.font.init()
pygame.mixer.init()
tile_size = 40
s_width, s_height = tile_size * 15, tile_size * 15
screen = pygame.display.set_mode((s_width, s_height))
pygame.display.set_caption('Nokia Ball')

Font = pygame.font.SysFont('Comicsans', 30)
Font1 = pygame.font.SysFont('Calibri', 15)
world = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 6],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2],
    [5, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0],
    [0, 2, 2, 3, 2, 2, 3, 2, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 2, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0],
    [0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 2],
    [0, 0, 0, 2, 2, 3, 3, 2, 2, 0, 2, 0, 0, 0, 0],
    [0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0],
    [0, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2],
    [0, 0, 0, 0, 2, 2, 2, 3, 3, 2, 2, 0, 2, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]
class PLAYER:
    def __init__(self, x,width, height):
        self.x = x
        self.width = width
        self.height = height
        self.y = 600
        self.color = random.choice([(123,211,222), (187, 12,45), (255,160,222), (111,222,1)])
        self.dx = 0
        self.dy = 0
        self.speed = 4
        self.jumping = False
        self.jump_power = -8
        self.gravity = 0.3
        self.lives = 5
        self.invincible = 0   
        self.jump = pygame.mixer.Sound('utils/jump.wav')


        self.player = pygame.Rect(self.x, self.y, self.width, self.height)

    def move_player(self):
        self.dx = 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.player.x - self.speed >= 0:
            self.dx -= self.speed
        if keys[pygame.K_RIGHT] and self.player.width + self.speed + self.player.x <= s_width:
            self.dx += self.speed
        if keys[pygame.K_UP] and not self.jumping:
            self.jump.play()
            self.dy += self.jump_power
            self.jumping = True
        
        

        if keys[pygame.K_s]:
            self.player.width = 15
            self.player.height = 15
            
        
        if keys[pygame.K_b]:
            self.player.width = self.width
            self.player.height = self.height
            
            
    def draw_player(self):
        pygame.draw.ellipse(screen, self.color, self.player)

        
        
def get_background(img):
    image = pygame.transform.scale(pygame.image.load(img), (s_width, s_height))
    screen.blit(image, (0,0))

def main():
    running = True
    player = PLAYER(100, 30, 30)
    filename = 'utils/rock.jpg'
    dirt_img = 'utils/dirt.jpg'
    grass_img = 'utils/grass1.png'
    lava_img = 'utils/lava1.jpg'
    coin_number = 0
    clock = pygame.time.Clock()
    worlds = []
    lavas = []  
    coins = []
    teleports = []
    coin_sound = pygame.mixer.Sound('utils/coin.wav')
    teleport_sound = pygame.mixer.Sound('utils/teleport.wav')
    
    row_count = 0
    for w in world:
            col_count = 0
            for tile in w:
                if tile == 1:
                    img = pygame.transform.scale(pygame.image.load(dirt_img), (tile_size, tile_size))
                elif tile == 2:
                    img = pygame.transform.scale(pygame.image.load(grass_img), (tile_size, tile_size))
                elif tile == 3:
                    img = pygame.transform.scale(pygame.image.load(lava_img) , (tile_size, tile_size))
                elif tile == 4:
                    coin = pygame.Rect(col_count * tile_size, row_count * tile_size, 20, 20)
                    coins.append(coin)
                
                else:
                    img = None

                if img:
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    worlds.append((img, img_rect, tile))
                    if tile == 3:
                        lavas.append(img_rect)


                if tile == 5:
                    teleport = pygame.Rect(col_count * tile_size, row_count * tile_size, 40,40)
                    teleports.append(teleport)
                elif tile == 6:
                    win = pygame.Rect((col_count * tile_size) + 30, row_count * tile_size, 40, 40)
                col_count += 1
            row_count += 1
    
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            

        if player.invincible > 0:
            player.invincible -= 1  

        get_background(filename)
        
    
        for wor in worlds:
            screen.blit(wor[0], wor[1])

        player.draw_player()
        player.move_player()
        player.player.x += player.dx

        for i in worlds:
            if i[1].colliderect(player.player) and i[2] != 3:
                if player.dx > 0:
                    player.player.right = i[1].left
                elif player.dx < 0:
                    player.player.left = i[1].right

        player.dy += player.gravity
        player.player.y += player.dy

        for i in worlds:
            if i[1].colliderect(player.player) and i[2] != 3:
                if player.dy > 0:
                    player.player.bottom = i[1].top
                    player.dy = 0
                    player.jumping = False
                elif player.dy < 0:
                    player.player.top = i[1].bottom
                    player.dy = 0

        if player.player.bottom > s_height:
            player.player.bottom = s_height
            player.dy = 0
            player.jumping = False     

        for lava in lavas:
            if lava.colliderect(player.player):
                if player.invincible == 0:  
                    player.lives -= 1
                    player.invincible = 60   
        
        for c in coins[:]:
            pygame.draw.ellipse(screen, 'yellow', c)
            if player.player.colliderect(c):
                coin_sound.play()
                coins.remove(c)
                coin_number += 1
        if player.lives == 0:
            screen.fill('black')
              
            lost = Font.render(f'You lost!  s',1, 'red')
            screen.blit(lost, (250,300))
            pygame.display.update()
            time.sleep(3)
            running = False

        for tele in teleports:
            pygame.draw.ellipse(screen, 'black', tele)
            if player.player.colliderect(tele):
                teleport_sound.play()
                time.sleep(2)
                player.player.x = 500
                player.player.y = -10
        pygame.draw.rect(screen,'blue', win)
    
        if player.player.colliderect(win):
            screen.fill('yellow')
            win_text = Font.render('You Won!', 1, 'green')
            screen.blit(win_text, (250, 300))
            pygame.display.update()
            time.sleep(3)
            running = False
        score_text = Font.render(f'Lives: {player.lives}',1, 'white')   
        coin_text = Font.render(f"Coins: {coin_number}", 1, 'yellow')
        
        screen.blit(score_text, (10, 10))
        screen.blit(coin_text, (470, 560))
        kichraytirish = Font1.render('Press (s) to get smaller',1, 'white')
        kattalashtirish = Font1.render('Press (b) to get bigger',1, 'white')
        x_y = Font1.render(f'x: {player.player.x} y: {player.player.y}', 1, 'white')
        screen.blit(x_y, (50, 10))
        if player.player.width < 20:
            screen.blit(kattalashtirish, (0,560))
        elif player.player.width > 20:
            screen.blit(kichraytirish, (0,560))
        pygame.display.update()
    pygame.quit()

if __name__ == "__main__":

    main()
