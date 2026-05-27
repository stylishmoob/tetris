import pygame
import sys
import random

BLACK=(0,0,0)
WHITE=(255,255,255)
CYAN=(0,255,255) #I
YELLOW=(255,255,0) #四角
BLUE=(0,0,255)#J
ORANGE=(255,165,0)#L
PURPLE=(128,0,128)#T
RED=(255,0,0)#Z
GREEN=(0,255,0)#S

CELL=30
NEXT_CELL=20
BOARD_X=250
BOARD_Y=20
score=0

I=[[1,1,1,1]]

O=[[2,2],
   [2,2]]
    
J=[[0,3],
   [0,3],
   [3,3]]
    
L=[[4,0],
   [4,0],
   [4,4]]
    
T=[[5,5,5],
   [0,5,0],]
    
Z=[[6,6,0],
   [0,6,6]]
    
S=[[0,7,7],
   [7,7,0]]

A=[]
shapes=[I,O,J,L,T,Z,S]
COLORS=[None,CYAN,YELLOW,BLUE,ORANGE,PURPLE,RED,GREEN]

def make_stage():
    global A
    for i in range(20):
        row=[]
        for j in range(10):
            row.append(0)
        A.append(row)

def turn_right(current_shape): 
    return [list(row)for row in zip(*current_shape)][::-1]
   
def turn_left(current_shape):
    return [list(row)for row in zip(*current_shape[::-1])]

def draw_stage(screen,current_shape,next_shape,stock_shape,font):
    screen.fill(WHITE)
    score_text=font.render(f"Score:{score}",True,BLACK)
    screen.blit(score_text,(50,50))
    #グリッド線
    for i in range(11):
        x=BOARD_X+i*CELL
        pygame.draw.line(screen,BLACK,(x,BOARD_Y),(x,BOARD_Y+CELL*20),2)

    for j in range(21):
        y=BOARD_Y+j*CELL
        pygame.draw.line(screen,BLACK,(BOARD_X,y),(BOARD_X+CELL*10,y),2)
    #固定図形
    for i in range(10):
        for j in range(20):
            draw_x=BOARD_X+i*CELL
            draw_y=BOARD_Y+j*CELL
            value_A=A[j][i]
            if value_A!=0: #Aは座標に変換されるとまずいから別のdraw変数を置く必要性
                pygame.draw.rect(screen,COLORS[value_A],[draw_x,draw_y,CELL,CELL],)
                pygame.draw.rect(screen,BLACK,[draw_x,draw_y,CELL,CELL],1)
    #移動図形
    for py in range(len(current_shape)): #数字と色をリンクさせる必要がある
        for px in range(len(current_shape[py])):
            draw_x=BOARD_X+(piece_x+px)*CELL
            draw_y=BOARD_Y+(piece_y+py)*CELL
            if current_shape[py][px]!=0:
                pygame.draw.rect(screen,COLORS[current_shape[py][px]],[draw_x,draw_y,CELL,CELL])
                pygame.draw.rect(screen,BLACK,[draw_x,draw_y,CELL,CELL],1)
    #次の図形
    for py in range(len(next_shape)): #数字と色をリンクさせる必要がある
        for px in range(len(next_shape[py])):
            draw_x=BOARD_X+NEXT_CELL*20+px*NEXT_CELL
            draw_y=BOARD_Y+NEXT_CELL*3+py*NEXT_CELL
            if next_shape[py][px]!=0:
                pygame.draw.rect(screen,COLORS[next_shape[py][px]],[draw_x,draw_y,NEXT_CELL,NEXT_CELL])
                pygame.draw.rect(screen,BLACK,[draw_x,draw_y,NEXT_CELL,NEXT_CELL],1)
    #next図形
    next_x=BOARD_X+NEXT_CELL*19
    next_y=BOARD_Y+NEXT_CELL*2
    pygame.draw.rect(screen,BLACK,[next_x,next_y,NEXT_CELL*5,NEXT_CELL*5],1)
    next_text=font.render("NEXT",True,BLACK)
    screen.blit(next_text,(next_x,next_y-30))
    #ストック図形
    if stock_shape is not None:
        for py in range(len(stock_shape)): #数字と色をリンクさせる必要がある
            for px in range(len(stock_shape[py])):
                draw_x=BOARD_X+NEXT_CELL*20+px*NEXT_CELL
                draw_y=BOARD_Y+NEXT_CELL*21+py*NEXT_CELL
                if stock_shape[py][px]!=0:
                    pygame.draw.rect(screen,COLORS[stock_shape[py][px]],[draw_x,draw_y,NEXT_CELL,NEXT_CELL])
                    pygame.draw.rect(screen,BLACK,[draw_x,draw_y,NEXT_CELL,NEXT_CELL],1)
    #stock図形
    stock_x=BOARD_X+NEXT_CELL*19
    stock_y=BOARD_Y+NEXT_CELL*20
    pygame.draw.rect(screen,BLACK,[stock_x,stock_y,NEXT_CELL*5,NEXT_CELL*5],1)
    stock_text=font.render("STOCK",True,BLACK)
    screen.blit(stock_text,(stock_x,stock_y-30))

#ランダムに図形を出現させる
def spawn_shape(): #戻してるからpieceが初期化される
    global piece_x,piece_y
    global I,J,L,T,Z,S
    piece_x=4
    piece_y=0
    return random.choice(shapes) #結果を外に返してるからreturn

#図形をAに固定する
def lock_shape(current_shape): 
    for y in range(len(current_shape)):
        for x in range(len(current_shape[y])):
            if current_shape[y][x] !=0:
                A[piece_y+y][piece_x+x]=current_shape[y][x] 

#図形をストックする


#コリジョンチェック
def can_move(current_shape,dx,dy): 
    for y in range(len(current_shape)):
        for x in range(len(current_shape[y])):
            if current_shape[y][x]!=0:
                check_x=x+piece_x+dx
                check_y=y+piece_y+dy
                if check_x<0 or check_x>=10:
                    return False
                if check_y>=20:
                    return False
                if A[check_y][check_x]!=0 and check_y>0:
                    return False
    return True

#揃ったら行消し
def clear_lines():
    new_A=[]
    global score
    for row in A:
        if all(cell !=0 for cell in row):#すべての行をチェックtruefalseで返す
            score+=1
            continue #一回ループをスキップできる
        new_A.append(row)        
    while len(new_A) <20:
        new_A.insert(0,[0]*10) #([],[])だからinsertで行ごと追い出せる
    return new_A

def game_over(current_shape):
    return not can_move(current_shape,0,0) 

def main():

    pygame.init()
    pygame.key.set_repeat(100,100)
    pygame.display.set_caption("テトリス")
    screen=pygame.display.set_mode((800,800))
    clock=pygame.time.Clock()
    font=pygame.font.SysFont("msgothic",36)
    global piece_x,piece_y
    is_game_over= False
    make_stage()
    timer=0
    lock_timer=0
    stock_shape=None
    can_stock=True
    current_shape=spawn_shape()
    next_shape=spawn_shape()

   
    while True:
         #eventないときも進むから毎フレーム進むから
        if not is_game_over:
            timer+=1
            if timer >=60 and can_move(current_shape,0,1): #ここforに合わせるかも
                piece_y+=1 
                timer=0
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()          
            #キー操作
            if not is_game_over:
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_s and can_move(current_shape,0,1):
                        piece_y +=1
                    if event.key==pygame.K_a and can_move(current_shape,-1,0):
                        piece_x -=1
                    if event.key==pygame.K_d and can_move(current_shape,1,0):
                        piece_x +=1
                    if event.key==pygame.K_e:
                        if can_move(turn_left(current_shape),0,0):
                            current_shape=turn_left(current_shape)
                    if event.key==pygame.K_r:
                        if can_move(turn_right(current_shape),0,0):
                            current_shape=turn_right(current_shape)
                    if event.key==pygame.K_q and can_stock:
                        if stock_shape is None:
                            stock_shape=current_shape
                            current_shape=next_shape
                            next_shape=spawn_shape()
                        else:
                            stock_shape,current_shape= current_shape,stock_shape
                        can_stock = False
                        
                            
                #図形固定           
                if not can_move(current_shape,0,1):
                    lock_timer +=1
                    if lock_timer >=10:
                        lock_shape(current_shape)
                        current_shape=next_shape
                        next_shape=spawn_shape()
                        lock_timer=0
                        can_stock=True
                        A[:]=clear_lines()
                        if game_over(current_shape):
                            is_game_over=True
                else:
                    lock_timer=0   
           
        if not is_game_over:  
            draw_stage(screen,current_shape,next_shape,stock_shape,font)
        else:     
            game_over_text=font.render("GAME OVER",True,RED)
            screen.blit(game_over_text,(300,300))
        pygame.display.update()
        clock.tick(60)
       
if __name__ == '__main__':
    main()






    
    
    





