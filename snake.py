import pygame
import random




class Snake:
    def __init__(self,win,size,length=5):
        self.win=win
        self.size=size
        self.body=[]  # ( surface, (x,y))

        for i in range(length):
            surf=pygame.Surface((size,size))
            surf.fill("green")
            x=(length-i)*size
            self.body.append(
                    (surf, [x,0] )
                    )
    def show(self):
        for surf,(x,y) in self.body:
            self.win.blit(surf,(x,y))
    def move(self,x,y):
        old_coords=[x,y]
        for surf, coords in self.body:
            tmp_coords=coords[:]
            coords[:]=old_coords
            old_coords[:]=tmp_coords
    def increase_length(self):
        _,coords=self.body[-1]
        surf=pygame.Surface((self.size,self.size))
        surf.fill("green")
        self.body.append((surf,coords[:]))
    def get_coords(self):
        return self.body[0][1]
    def check_collides(self,coords):
        for _,coords_ in self.body:
            if coords_==coords:
                return True
        return False
    def collides_with_self(self):
        _,head_cords=self.body[0]
        for _,coords in self.body[1:]:
            if head_cords==coords:
                return True
        return False


def randcoords(width,height,size):

    "Returns random cordinate under width and height"

    rx= random.randrange(0,width,size)
    ry= random.randrange(0,height,size)
    return [rx,ry]

EXIT=0
CONTINUE=1

class Game:
    def game_over(self,win,score):
        font=pygame.font.SysFont("Courier",30)

        width,height=win.get_size()
        
        text_surface=font.render("Game Over!","yellow","red")
        instruction=font.render("Press Space to play Again.","yellow","red")
        score_board=font.render(f"Your score was :{score}","yellow","red")
        running=True

        text_width,text_height=text_surface.get_size()
        iw,ih=instruction.get_size()
        sw,sh=score_board.get_size()
        
        mid_x= (width-text_width)//2
        mid_y= (height-text_height)//2
        while running: 
            win.fill("black")
            for ev in pygame.event.get():
                if ev.type==pygame.QUIT:
                    return EXIT
            keys=pygame.key.get_pressed()
            win.blit(text_surface,(mid_x,mid_y))
            win.blit(instruction,(mid_x,mid_y+sh))
            win.blit(score_board,(mid_x,mid_y+sh+ih))
            if keys[pygame.K_SPACE]:
                running=False
            pygame.display.update()
        
        return CONTINUE

    def gameloop(self):

        win_width=self.win_width
        win_height=self.win_height
        win=self.win
        clock=pygame.time.Clock()

        size=20

        self.score=score=0

        running=True

        dx=0
        dy=0

        xdir=1
        ydir=0

        ret_code=EXIT

        snake=Snake(win,size)

        fruit=pygame.Surface((size,size))
        fruit.fill("red")
        fcoords=randcoords(win_width,win_height,size)
        self.score=score=0
        while running:
            win.fill("black")
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    running=False
            keys=pygame.key.get_pressed()
            if ydir:
                if keys[pygame.K_LEFT]:
                    xdir=-1
                    ydir=0
                if keys[pygame.K_RIGHT]:
                    xdir= 1
                    ydir=0
            if xdir:
                if keys[pygame.K_UP]:
                    xdir=0
                    ydir=-1
                if keys[pygame.K_DOWN]:
                    xdir=0
                    ydir=1
            if snake.check_collides(fcoords):
                score+=1
                self.score=score
                fcoords=randcoords(win_width,win_height,size)
                snake.increase_length()
            if snake.collides_with_self():
                ret_code=CONTINUE
                running=False
            dx = dx + size*xdir
            dx = dx % win_width
            dy = dy + size*ydir
            dy = dy % win_height
            snake.move(dx,dy)
            snake.show()
            win.blit(fruit,fcoords)
            pygame.display.update()
            clock.tick(10)
        return ret_code
    def mainloop(self):

        pygame.init()

        self.win_width,self.win_height=800,600

        self.win=pygame.display.set_mode((self.win_width,self.win_height))

        while True:
            ret_code=self.gameloop()
            if ret_code==EXIT:
                break
            ret_code=self.game_over(self.win,self.score)
            if ret_code==EXIT:
                break

if __name__=='__main__':
    Game().mainloop()
