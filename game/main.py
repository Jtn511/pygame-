# 導入函式庫
import pygame
from random import randint, choice

# 初始化
pygame.init()

# 設定視窗大小
screen = WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode(screen)

# 鼠標試做
arrow_string = (
    "XXX             ",
    "X.XX            ",
    "X..X            ",
    "XX.XX           ",
    " X..XX    XXX   ",
    " XX..X XX X.XX  ",
    "  XX.XXX.XX..X  ",
    "   X..X...X..XX ",
    "   XX.XX..XX..XX",
    "  XXX..XX..XX..X",
    "  X.XX..XX..X..X",
    "  X..X...X.....X",
    "  X..XX........X",
    "  XX..X........X",
    "   XX..........X",
    "   XXX.........X",
    "   XXXX........X",
    "   X..X........X",
    "   XX..........X",
    "    XXX.......XX",
    "      XXXXXXXXX ",
    "                ",
    "                ",
    "                "
)
cursors = pygame.cursors.compile(arrow_string)

# 設定鼠標樣式
pygame.mouse.set_cursor((16, 24), (0, 0), cursors[0], cursors[1])

# 顏色定義
skyblue = (176, 224, 230)
blue = (0, 0, 150)
black = (0, 0, 0)
white = (255, 255, 255)
gray = (105, 105, 105)

clock = pygame.time.Clock()

MSJH = "msjhbd.ttc" #微軟正黑體.ttc檔
# 文字 (創建文字矩形，設定大小位置)
class Text:
    def __init__(self, content = "", position = (-100, -100), fontsize = 1, font=None, color=white):
        self.content = content
        self.position = position
        self.fontsize = fontsize
        self.color = color
    
        self.fontsize = pygame.font.Font(font, self.fontsize)
        self.text = self.fontsize.render(self.content, True, self.color)
        self.rect = self.text.get_rect()
        self.rect.center = self.position
        screen.blit(self.text, self.rect)

# 暫停
class Pause(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("pause.png")
        self.rect = self.image.get_rect()
    def update(self):
        self.rect.center = (screen.get_width()/2, screen.get_height()/2)
        screen.blit(pause.image, pause.rect)

# DVD 方塊
class DVD(pygame.sprite.Sprite):
    def __init__(self, speed = [choice([-1, 1]), choice([-1, 1])]):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(f"DVD{randint(1, 5)}.png")
        self.rect = self.image.get_rect()
        self.rect.center = (screen.get_width()/2, screen.get_height()/2)
        self.speed = pygame.Vector2(speed)
        self.up = self.down = self.up_c = self.down_c = self.score = 0

    # 隨機改變DVD顏色
    def image_next(self):
        self.image = pygame.image.load(f"DVD{randint(1, 5)}.png")

    # 碰撞
    def collide(self, object = None):
        blick_collide = pygame.sprite.spritecollide(self, bricks, False)
        if object == board:
            # 撞到板子，根據中心點相對位置彈出
            self.speed.x = (self.rect.center[0]-board.rect.center[0])
            self.speed.y = (self.rect.center[1]-board.rect.center[1])
            self.speed = self.speed.normalize() * 7
            self.speed.y = -abs(self.speed.y)
            # 給予向上加速度以免變成平行移動
            if self.speed.y > -1:
                self.speed.y -= 1
            # 變色
            self.image_next()
        elif blick_collide:
            self.score += randint(199, 503) # 打掉磚塊加分

            # 根據碰撞區域、移動速度推斷撞擊點，以此決定X Y軸反彈動作
            if abs(self.rect.clip(blick_collide[0]).left - self.rect.right) <= abs(self.speed.x):
                self.speed.x = -abs(self.speed.x)
            elif abs(self.rect.clip(blick_collide[0]).right - self.rect.left) <= abs(self.speed.x):
                self.speed.x = abs(self.speed.x)

            if abs(self.rect.clip(blick_collide[0]).top - self.rect.bottom) <= abs(self.speed.y):
                self.speed.y = -abs(self.speed.y)
            elif abs(self.rect.clip(blick_collide[0]).bottom - self.rect.top) <= abs(self.speed.y):
                self.speed.y = abs(self.speed.y)
            self.image_next()
            bricks.remove(blick_collide) # 將碰撞的磚塊移除
        else:        # 撞牆反彈
            if self.rect.right >= screen.get_width() or self.rect.left <= 0:
                self.speed.x *= -1
                self.score -= randint(5, 49)
                if self.score < 0:
                    self.score = 0
                self.image_next()
            if self.rect.bottom >= screen.get_height() or self.rect.top <= 0:
                self.speed.y *= -1
                self.score -= randint(5, 49)
                if self.score < 0:
                    self.score = 0
                self.image_next()

    def update(self):

        # move 才動
        if move:
            # X軸 邊界偵測
            if self.rect.left + int(self.speed.x) < 0:
                self.rect.left = 0
            elif self.rect.right + int(self.speed.x) > screen.get_width():
                self.rect.right = screen.get_width()
            else: self.rect.x += int(self.speed.x)

            # Y軸 邊界偵測
            if self.rect.top + int(self.speed.y) < 0:
                self.rect.top = 0
            elif self.rect.bottom + int(self.speed.y) > screen.get_height():
                self.rect.bottom = screen.get_height()
            else: self.rect.y += int(self.speed.y)
        
        self.collide()

        # 防彈跳 前態
        self.up = pygame.key.get_pressed()[pygame.K_UP]
        self.down = pygame.key.get_pressed()[pygame.K_DOWN]

# 板子
class Board(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("board.png")
        self.rect = self.image.get_rect()
        self.rect.center = (screen.get_width() / 2, screen.get_height()-50)
        self.mouse = (screen.get_width()/2, screen.get_height()/2)

    def update(self):
        if not move: return # 暫停時不動作
        # 偵測方向鍵是否動作以及滑鼠位置
        if pygame.key.get_pressed()[pygame.K_LEFT] or pygame.mouse.get_pos()[0]-self.mouse[0] < 0:
            if self.rect.left > 0:
                if pygame.key.get_pressed()[pygame.K_LEFT] or abs(pygame.mouse.get_pos()[0]-self.mouse[0]) > 10:
                    self.rect.left -= 20 # 將滑鼠最大速度限制為每幀20
                else:
                    self.rect.left += pygame.mouse.get_pos()[0]-self.mouse[0]
            else:
                self.rect.left = 0
        if pygame.key.get_pressed()[pygame.K_RIGHT] or pygame.mouse.get_pos()[0]-self.mouse[0] > 0:
            if self.rect.right < screen.get_width():
                if pygame.key.get_pressed()[pygame.K_RIGHT] or abs(pygame.mouse.get_pos()[0]-self.mouse[0]) > 10:
                    self.rect.right += 20
                else:
                    self.rect.right += pygame.mouse.get_pos()[0]-self.mouse[0]
            else: self.rect.right = screen.get_width()
        pygame.mouse.set_pos(self.mouse) # 每幀將滑鼠位置歸位，以免到了螢幕邊界而偵測不到移動。

# 磚塊
class Brick(pygame.sprite.Sprite):
    def __init__(self, pos):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("brick.png")
        self.rect = self.image.get_rect()
        self.rect.center = pos

# 選擇箭頭
class Arrow(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("arrow.png")
        self.rect = self.image.get_rect()
        self.target = None
    def update(self):
        self.rect.center = self.target
        self.rect.right = self.target[0]

# 分數板
class ScoreImage(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("score.png")
        self.rect = self.image.get_rect()
    def update(self):
        self.rect.center = screen.get_width()/2, screen.get_height()/2
        screen.blit(self.image, self.rect)
        pass

# 鳥
class Bird(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("bird.png")
        self.rect = self.image.get_rect()
        self.origin = self.rect.center = pygame.Vector2(200, screen.get_height()/2)
        self.offset = pygame.Vector2(0, 0)
        self.g = pygame.Vector2(0, 0.35) #重力加速度
        self.r = 115 #可拖動半徑
        self.speed = pygame.Vector2(0, 0)
        self.draged = False
        self.move = False
        self.ret = False
        self.space_flag = False
    def update(self):
        # 鳥超出視窗或是停止移動時 self.ret = True
        self.ret = (abs(self.speed.x) < 0.1 and abs(self.speed.y) < 1) or self.rect.right < 0 or self.rect.left > screen.get_width() or pygame.key.get_pressed()[pygame.K_r]
        if dragging and not self.move:
            # 利用滑鼠與中心點的偏移校正座標
            pos = pygame.Vector2(pygame.mouse.get_pos()) - self.offset
            if (self.origin - pos).length() < self.r:
                self.rect.center = pos
            else:
                # 利用向量計算求出超過可拖曳半徑時，鳥會顯示在的座標。
                self.rect.center = (pos - self.origin).normalize() * self.r + self.origin 
            pygame.draw.line(screen, black, self.origin, self.rect.center) # 在起始點與鳥中心畫線
            self.draged = True
        elif self.draged: # 設定初速度、旗標
            self.speed += (self.origin - self.rect.center) / 6 # 初速度
            self.draged = False
            self.move = True
        elif self.ret and self.move: # 鳥超出視窗或是停止移動時扣分並回原位
            background.score -= 100
            self.__init__()
        elif pygame.key.get_pressed()[pygame.K_SPACE] and not self.space_flag: # 按下空白鍵加速
            self.speed *= 2
        elif self.move:
            if self.rect.bottom >= background.rect.top-1:
                self.rect.bottom = background.rect.top-1
                self.speed.y *= -0.3 # 反作用力
                self.speed.x *= 0.95 # 動摩擦力
            
            self.speed += self.g # 重力加速
            self.rect.center += self.speed # 移動
            
            if self.rect.bottom > background.rect.top:
                self.rect.bottom = background.rect.top-1
        self.space_flag = pygame.key.get_pressed()[pygame.K_SPACE]
        print(f"\r{self.speed}                ", end = "")

# 背景
class Background(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("background.png")
        self.rect = self.image.get_rect()
        self.rect.bottom = screen.get_height()
        self.score = 0

# 豬
class Pig(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("pig.png")
        self.rect = self.image.get_rect()
        self.rect.right = screen.get_width()
        self.rect.bottom = background.rect.top - 1
        self.rect.x -= randint(0, screen.get_width() / 2)
        self.rect.y -= randint(0, background.rect.top - self.rect.height)
    def update(self):
        # 豬被擊中
        if self.rect.colliderect(bird.rect):
            self.__init__()
            bird.__init__()
            background.score += 500

# 選擇模式
class Mode():
    def __init__(self):
        self.initial = True
        self.game1 = False
        self.lock = False
        self.mode = "initial"

    def select(self, mode = None):
        self.mode = mode
        self.initial = False
        self.game1 = False
        self.game2 = False
        self.lock = False

        if self.mode == "initial":
            pygame.event.set_grab(False)
            pygame.mouse.set_visible(True) 
            pygame.mouse.set_pos(screen.get_width()/2, screen.get_height()/2)
            self.initial = True
        elif self.mode == "game1":
            pygame.event.set_grab(True)
            pygame.mouse.set_visible(False)
            board.__init__()
            ddd.__init__([randint(1, 5)*choice([-1, 1]), randint(1, 5)])
            bricks.empty()
            for i in range(3):
                for j in range(6): 
                    if i % 2:
                        pos = (screen.get_width()/2-375+150*j, 60+100*i)
                    elif j<5:
                        pos = (screen.get_width()/2 - 300 + 150*j, 60+100*i)
                    brick = Brick(pos)
                    bricks.add(brick)
            self.game1 = True
        elif self.mode == "game2":
            pygame.event.set_grab(False)
            pygame.mouse.set_visible(True)
            self.game2 = True
            bird.__init__()
            pig.__init__()
            background.__init__()
        elif self.mode == "lock":
            pygame.event.set_grab(True)
            pygame.mouse.set_visible(False)
            self.lock = True
            dvd.__init__()
mode = Mode()

initial_screen = pygame.sprite.Group()
game1 = pygame.sprite.Group()
game2 = pygame.sprite.Group()
lock = pygame.sprite.Group()

bricks = pygame.sprite.Group()

score_image = ScoreImage()
dvd = DVD()
ddd = DVD()
board = Board()
arrow = Arrow()
pause = Pause()
background = Background()
bird = Bird()
pig = Pig()

initial_screen.add(arrow)
game1.add(ddd, board)
game2.add(background, bird, pig)
lock.add(dvd)


mouse_motion = False
run = True
mode_flag = True
downed_flag = False
down_c = 1
up_c = 1
mouse_click = False
esc = False
move = False
space_flag = False
dragging = False

# 主程式
while run:
    # 幀率
    clock.tick(60)

    for event in pygame.event.get():
        # 偵測退出以及其他事件，設定旗標避免重複偵測
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.MOUSEMOTION:
            mouse_motion = True
        else:
            mouse_motion = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_click = True
                if bird.rect.collidepoint(event.pos):
                    dragging = True
                    bird.offset = pygame.Vector2(event.pos) - bird.rect.center
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                dragging = False
        else: mouse_click = False
    if mode.initial: # 初始畫面
        if not esc and pygame.key.get_pressed()[pygame.K_ESCAPE]:
            pygame.quit()
        screen.fill(gray)
        title = Text("Select Mode", (screen.get_width()/2, screen.get_height()/14), int(screen.get_width()/15))
        mode1 = Text("DaBrick", (screen.get_width()/2, screen.get_height()/3), int(screen.get_width()/18))
        mode2 = Text("MadIsland", (screen.get_width()/2, screen.get_height()/2), int(screen.get_width()/18))
        mode3 = Text("Locky", (screen.get_width()/2, screen.get_height()*2/3), int(screen.get_width()/18))
        nope = Text("", (-50, -50), 1)
        halo = Text("按下Esc以退出程式", (screen.get_width()/2, screen.get_height()*49/50), int(screen.get_width()/50), font = MSJH)
        
        modes = [mode1, mode2, mode3, nope]
        # modes 決定箭頭位置，若是nope則箭頭不顯示

        if mode_flag:
            i = 0
            mode_flag = False
        
        # 下面都是利用旗標做正緣觸發
        down_flag = pygame.key.get_pressed()[pygame.K_DOWN]
        up_flag = pygame.key.get_pressed()[pygame.K_UP]
        if mouse_motion: # 滑鼠移動時取得位置，若是在選項上面則顯示箭頭
            for n in range(3):
                if modes[n].rect.collidepoint(pygame.mouse.get_pos()):
                    i = n
                    break
            else:
                i = 3

        if down_flag: # 方向鍵向下則箭頭往下顯示
            if down_flag != downed_flag or not down_c:
                if i < 2:
                    i += 1
                else: i = 0
            else:
                if 0 < down_c < 80:
                    down_c += 1
                else:
                    down_c = 0
        else: down_c = 1

        if up_flag: # 方向鍵向上則箭頭往上顯示
            if up_flag != uped_flag or not up_c:
                if i > 0:
                    i -= 1
                else: i = 2
            else:
                if 0 < up_c < 80:
                    up_c += 1
                else:
                    up_c = 0
        else: up_c = 1
        downed_flag = pygame.key.get_pressed()[pygame.K_DOWN]
        uped_flag = pygame.key.get_pressed()[pygame.K_UP]

        arrow.target = modes[i].rect.left, modes[i].rect.center[1]

        if mouse_click or pygame.key.get_pressed()[pygame.K_RETURN]: # Enter或是左鍵觸發確認進入
            if i == 0:
                mode.select("game1")
            elif i == 1:
                mode.select("game2")
            elif i == 2:
                mode.select("lock")

        initial_screen.update() # 執行initial_screen群組中所有sprite的update()
        initial_screen.draw(screen)     
    elif mode.game1: # 憤怒島
        if len(bricks): #偵測磚塊存在與否
            screen.fill(gray)
            if ddd.rect.bottom >= screen.get_height():
                ddd.rect.center = (screen.get_width()/2, screen.get_height()/2)
                ddd.speed = pygame.Vector2([randint(1, 5)*choice([-1, 1]), randint(1, 5)])
                ddd.score -= 1000
                move = False
            if pygame.sprite.collide_rect(ddd, board):
                ddd.collide(board)
            game1.update() # 執行game1群組中所有sprite的update()
            game1.draw(screen)
            bricks.draw(screen)
            if pygame.key.get_pressed()[pygame.K_SPACE] and not space_flag: # 空格鍵暫停
                move = not move
            if not move: # 暫停
                pause.update()
            Text(f"Score: {ddd.score}", (100, 20), 30)
        else: # 磚塊清空時結算分數
            screen.fill(gray)
            game1.draw(screen)
            Text(f"Score: {ddd.score}", (100, 20), 30)
            score_image.update() # 分數板
            Text(f"{ddd.score}", (screen.get_width()/2, screen.get_height()/2), 100) # 分數
    elif mode.game2:
        screen.fill(skyblue)
        Text(f"Score: {background.score}", (100, 20), 30)
        game2.update() # 執行game2群組中所有sprite的update()
        game2.draw(screen)
    elif mode.lock:
        screen.fill(blue)
        Text(f"Speed: {int(dvd.speed.length())}", (100, 20), 30) # 顯示速度 (1~10)
        
        # 方向鍵上下控制速度
        if pygame.key.get_pressed()[pygame.K_UP] or pygame.key.get_pressed()[pygame.K_DOWN]:
            if pygame.key.get_pressed()[pygame.K_UP] != dvd.up:
                if 1 < dvd.speed.length() < 10:
                    dvd.speed *= (dvd.speed.length() + 1) / dvd.speed.length()
            elif pygame.key.get_pressed()[pygame.K_DOWN] != dvd.down:
                if dvd.speed.length() > 2:
                    if dvd.speed.x != 0:
                        dvd.speed *= (dvd.speed.length() - 1) / dvd.speed.length()
        lock.update()
        lock.draw(screen)
        if pygame.key.get_pressed()[pygame.K_SPACE] and not space_flag:
            move = not move
        if not move:
            pause.update()
    space_flag = pygame.key.get_pressed()[pygame.K_SPACE]
    if pygame.key.get_pressed()[pygame.K_ESCAPE]: # 按下Esc離開
        if not esc:
            esc = True
            move = False
            mode.select("initial")
            bricks.empty()
    else: esc = False
    pygame.display.update()

pygame.quit()