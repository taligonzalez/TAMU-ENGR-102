import pygame,sys,random
pygame.init()
screen=pygame.display.set_mode((700,700))
pygame.display.set_caption("maze game")
maze=[[1,1,1,1,1,1,1,1,1,1,1],
      [1,2,0,1,0,0,0,0,1,1,1],
      [1,5,0,4,0,1,1,0,0,1,1],
      [1,0,0,0,0,1,0,4,0,1,1],
      [1,1,1,0,1,1,1,1,0,0,1],
      [1,4,0,0,0,0,1,0,0,0,1],
      [1,0,1,0,1,1,1,1,1,1,1],
      [1,0,1,0,0,0,0,0,4,0,1],
      [1,0,1,0,1,1,1,1,0,0,1],
      [1,3,1,4,1,0,0,0,0,0,1],
      [1,1,1,1,1,1,1,1,1,1,1]]
pxi=1
pyi=1
food=0
can_exit=False
pc=(200,30,47)
pc2 = (0,0,255)
def draw_maze(maze):
    x=0
    y=0
    for line in maze:
        for tile in line:
            if tile==1:
                pygame.draw.rect(screen,(171,218,252),(x,y,65,65))
            if tile==2:
                pygame.draw.rect(screen, pc, (x, y, 65, 65))
            if tile==3:
                if can_exit:
                    pygame.draw.rect(screen, (113, 180, 141), (x, y, 65, 65))
                else:
                    pygame.draw.rect(screen, (184,51,106), (x, y, 65, 65))
            if tile==4:
                pygame.draw.rect(screen, (196, 144, 209), (x, y, 65, 65))
            if tile==5:
                pygame.draw.rect(screen,pc2,(x,y,65,65))
            x+=65
        y+=65
        x=0
def word_pic(word):
    font=pygame.font.Font("NanumPenScript-Regular.ttf",60)
    pic=font.render(word,True,(0,0,0))
    return pic
def win():
    global maze,pc
    r=random.randint(0,200)
    g=random.randint(0,200)
    b=random.randint(0,200)
    pc=(r,g,b)





yay=False
while True:
    screen.fill((229,252,255))
    draw_maze(maze)
    if not yay:
        screen.blit(word_pic("score:"+str(food)),(10,0))
        if food==5:
            can_exit=True
    else:
        win()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                thing = maze[pyi - 1][pxi]
                if thing==0:
                    maze[pyi-1][pxi]=2
                    maze[pyi][pxi]=0
                    pyi-=1
                elif thing==4:
                    food+=1
                    maze[pyi - 1][pxi] = 2
                    maze[pyi][pxi] = 0
                    pyi -= 1
            if event.key==pygame.K_DOWN:
                thing=maze[pyi+1][pxi]
                if thing==0:
                    maze[pyi+1][pxi]=2
                    maze[pyi][pxi]=0
                    pyi+=1
                elif thing==4:
                    food+=1
                    maze[pyi + 1][pxi] = 2
                    maze[pyi][pxi] = 0
                    pyi += 1
                elif thing==3 and can_exit:
                    pxi=5
                    pyi=5
                    maze = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
                    yay=True
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                thing=maze[pyi][pxi-1]
                if thing==0:
                    maze[pyi][pxi-1]=2
                    maze[pyi][pxi]=0
                    pxi-=1
                elif thing==4:
                    food+=1
                    maze[pyi][pxi - 1] = 2
                    maze[pyi][pxi] = 0
                    pxi -= 1
            if event.key==pygame.K_RIGHT:
                thing=maze[pyi][pxi+1]
                if thing==0:
                    maze[pyi][pxi+1]=2
                    maze[pyi][pxi]=0
                    pxi+=1
                elif thing==4:
                    food+=1
                    maze[pyi][pxi + 1] = 2
                    maze[pyi][pxi] = 0
                    pxi += 1


        #player 2
        
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_w:
                thing = maze[pyi - 1][pxi]
                if thing==0:
                    maze[pyi-1][pxi]=2
                    maze[pyi][pxi]=0
                    pyi-=1
                elif thing==4:
                    food+=1
                    maze[pyi - 1][pxi] = 2
                    maze[pyi][pxi] = 0
                    pyi -= 1
            if event.key==pygame.K_s:
                thing=maze[pyi+1][pxi]
                if thing==0:
                    maze[pyi+1][pxi]=2
                    maze[pyi][pxi]=0
                    pyi+=1
                elif thing==4:
                    food+=1
                    maze[pyi + 1][pxi] = 2
                    maze[pyi][pxi] = 0
                    pyi += 1
                elif thing==3 and can_exit:
                    pxi=5
                    pyi=5
                    maze = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
                    yay=True
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_a:
                thing=maze[pyi][pxi-1]
                if thing==0:
                    maze[pyi][pxi-1]=2
                    maze[pyi][pxi]=0
                    pxi-=1
                elif thing==4:
                    food+=1
                    maze[pyi][pxi - 1] = 2
                    maze[pyi][pxi] = 0
                    pxi -= 1
            if event.key==pygame.K_d:
                thing=maze[pyi][pxi+1]
                if thing==0:
                    maze[pyi][pxi+1]=2
                    maze[pyi][pxi]=0
                    pxi+=1
                elif thing==4:
                    food+=1
                    maze[pyi][pxi + 1] = 2
                    maze[pyi][pxi] = 0
                    pxi += 1


    pygame.display.update()