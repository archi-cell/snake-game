import pygame
import random
pygame.init()

# Colors
green=(0,255,0)
red=(255,0,0)
white=(255,255,255)
black=(0,0,0)
grey=(46,64,83)
yellow=(241,196,15)
dark=(30,30,30)
brightG=(39,174,96)
brightR=(231,76,60)
orange=(243,156,18)

screen_width=900
screen_height=500
gameWindow=pygame.display.set_mode((screen_width, screen_height))


bgimg=pygame.image.load("front.png")
bgimg=pygame.transform.scale(bgimg,(screen_width,screen_height)).convert_alpha()

gameimg=pygame.image.load("background.jpg")
gameimg=pygame.transform.scale(gameimg,(screen_width,screen_height)).convert_alpha()
pygame.display.set_caption("Snakes")
pygame.display.update()
font=pygame.font.SysFont(None,55)



def text_screen(text,color,x,y):
    screen_text=font.render(text,True,color)
    gameWindow.blit(screen_text,[x,y])
def plot_snake(gameWindow, color,snk_list,snake_size):
    for x,y in snk_list:
        pygame.draw.rect(gameWindow,color,[x,y,snake_size,snake_size])

def welcome():
    clock=pygame.time.Clock()
    exit_game=False;
    while not exit_game:
        
        gameWindow.blit(bgimg,(0,0))
        # text_screen("Welcome to Snakes",yellow,250,250)
        text_screen("Press Spacebar to Play",black,230,350)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                exit_game=True
            if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_SPACE:
                        gameloop()
        pygame.display.update()
        clock.tick(60)
            

def gameloop() :
    exit_game=False
    game_over=False
    snake_x=45
    snake_y=55
    snake_size=20
    velocity_x=0
    velocity_y=0
    fps=50
    score=0
    snk_list=[]
    snake_length=1
    velocity_init=5
    with open("score.txt","r") as f:
        high_score=f.read()
    food_x=random.randint(20,int(screen_width/2))
    food_y=random.randint(20,int(screen_height/2))
    
    clock=pygame.time.Clock()

    while not exit_game :

        if game_over:
            with open("score.txt","w") as f:
                f.write(str(high_score))
            gameWindow.fill(dark)
            text_screen("Game Over!! Press Enter to restart",orange,100,100)
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game=True
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RETURN:
                        welcome()

        
        else:

            for event in pygame.event.get():

                
                    
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RIGHT :
                        velocity_x=velocity_init
                        velocity_y=0
                    if event.key==pygame.K_LEFT:
                        velocity_x= -velocity_init
                        velocity_y=0
                    if event.key==pygame.K_w :
                        velocity_y = -velocity_init
                        velocity_x = 0
                    if event.key==pygame.K_s:
                        velocity_x=0
                        velocity_y=velocity_init
                    if event.key==pygame.K_UP :
                        velocity_y = -velocity_init
                        velocity_x = 0
                    if event.key==pygame.K_DOWN:
                        velocity_x=0
                        velocity_y=velocity_init

                if event.type==pygame.QUIT:
                    exit_game=True
        
            snake_x +=velocity_x
            snake_y +=velocity_y
            
                
            if abs(snake_x-food_x)<6 and abs(snake_y-food_y)<6:
                score +=10
                
                food_x=random.randint(20,int(screen_width/2))
                food_y=random.randint(20,int(screen_height/2))
                if score>int(high_score):
                    high_score=score
                snake_length += 5

            gameWindow.fill(white)
            gameWindow.blit(gameimg,(0,0))
            text_screen("Score: " + str(score) + "  High Score: "+str(high_score),dark,5,5)
            pygame.draw.rect(gameWindow,brightR,(food_x,food_y,snake_size,snake_size))
            
            

            head=[]
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)
            if len(snk_list)>snake_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over=True

            if snake_x<0 or snake_x>screen_width or snake_y<0 or snake_y>screen_height:
                game_over=True

            plot_snake(gameWindow,black,snk_list,snake_size)
        pygame.display.update()
        clock.tick(fps)
    


    pygame.quit()
    quit()

welcome()
gameloop()
