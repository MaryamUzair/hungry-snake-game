import pygame
import time
import random 
import sys

pygame.init()

screen_width = 400
screen_height = 300
gaming = True
score = 0
window = pygame.display.set_mode((screen_width,screen_height))
font = pygame.font.Font(None,25)

white = (255,255,255)
black = (0,0,0)

color = white
bgcolor = black
d_cilck = 0

backround_big = pygame.image.load("backdrop.png").convert()
backround = pygame.transform.scale(backround_big ,(400,300))

snake = pygame.image.load("snake.jpg").convert()


img_food_big = pygame.image.load("food.png").convert_alpha()
img_food= pygame.transform.scale(img_food_big ,(20,20))

pygame.mixer.music.load("bg_music.mp3")
pygame.mixer.music.play()
pygame.mixer.music.set_volume(0.2)

eat_sound = pygame.mixer.Sound("eat.mp3")

gameover_sound = pygame.mixer.Sound("gameover.mp3")


class Snake:
    def __init__(self):
        self.body = [(screen_width/2 - 20*i , screen_height/2) for i in range(4)]
        self.direction = (0,1)

    def move(self):
      dx,dy = self.direction  
      new_head =((self.body[0][0] + 20*dx) % screen_width, (self.body[0][1] + 20*dy) %screen_height)
      self.body.insert(0, new_head) 
      self.body.pop()

    def give_head(self):
        head_cor = self.body[0]
        return head_cor
    
    def give_tail(self):
        dx,dy = self.direction  
        new_tail =((self.body[-1][0] + 20*dx) % screen_width, (self.body[-1][1] + 20*dy) % screen_height)
        self.body.append(new_tail)

    def give_body(self):
        return self.body[1: ]
        

class Food:
    def __init__(self):
        self.food_pos = (random.randint(20, screen_width - 20) , random.randint(20, screen_height - 20))
    

    def respon(self):
        self.food_pos = (random.randint(20, screen_width - 20) , random.randint(20, screen_height - 20))
    
class Bomb:
    def __init__(self):
        self.food_pos = (random.randint(20, screen_width - 20) , random.randint(20, screen_height - 20))
    

    def respon(self):
        self.food_pos = (random.randint(20, screen_width - 20) , random.randint(20, screen_height - 20))

fd  = Food()
snake_ob = Snake()
bomb_ob = Bomb()
cl = pygame.time.Clock()

while gaming:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            gaming = False
            pygame.quit()
            sys.exit()

        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_DOWN:
                snake_ob.direction = (0,1)
            if i.key == pygame.K_UP:
                snake_ob.direction = (0,-1)
            if i.key == pygame.K_RIGHT:
                snake_ob.direction = (1,0)
            if i.key == pygame.K_LEFT:
                snake_ob.direction = (-1,0)
            if i.key == pygame.K_d:
                if d_cilck == 0 :
                    color = white
                    bgcolor = black
                    d_cilck = 1
                else:
                    color = black
                    bgcolor = white
                    d_cilck = 0
        
                        

    window.blit(backround, (0,0))
    snake_ob.move()

    text = font.render(f"Score: {score}" ,True ,color)
    window.blit(text, (40,30))

    x,y = snake_ob.give_head()

    body_values = snake_ob.give_body()
  
    if snake_ob.give_head() in snake_ob.give_body():
        gameover_sound.play()
        gameover = font.render("GAMEOVER  you ate your self " ,True ,color)
        gameover_sound.play()
        window.blit(gameover, (80, 150))
        time.sleep(5)
        pygame.display.update()
        time.sleep(5)
        gaming = False

    for i in snake_ob.body:
        pygame.draw.rect(window, (200, 200, 200), (i[0], i[1], 20, 20)) 

    snake_head = pygame.draw.rect(window, (40, 40, 40),(x,y,20,20))
    food = pygame.draw.rect(window, (113, 187, 34), (fd.food_pos[0],fd.food_pos[1],20,20))
    bomb = pygame.draw.rect(window, (0, 0, 0), (bomb_ob.food_pos[0],bomb_ob.food_pos[1],20,20))
    window.blit(img_food,(fd.food_pos) )


    if snake_head.colliderect(food):
        score += 1    
        eat_sound.play()   
        text = font.render(f"Score: {score}" ,True ,color)
        window.blit(text, (40,30))
        print(f"score: {score}")
        fd.respon()
        snake_ob.give_tail()  

        if snake_head.colliderect(bomb):
            score -= 1    
            eat_sound.play()   
            text = font.render(f"Score: {score}" ,True ,color)
            window.blit(text, (40,30))
            print(f"score: {score}")
            bomb_ob.respon()


    cl.tick(5)
    pygame.display.update()