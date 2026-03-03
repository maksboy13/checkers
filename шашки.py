import pygame

# ИНИЦИАЛИЗАЦИЯ ОКНА ПИГЕЙМ

pygame.init()

B = (20, 20, 50)
GB = (100, 100, 120)
W = (240, 240, 220)
GW = (180, 180, 160)

screen = pygame.display.set_mode((480, 540))
screen.fill(W)



board = [] # ШАХМАТНОЕ ПОЛЕ

# КЛЕТКА

class cell ():

    def __init__(self, x, y): # ИНИЦИАЛИЗАЦИФ
        self.x = x - 1
        self.y = y - 1
        self.color = ""
        self.selected = False
        self.boost = False

    def render(self): # ОТРИСОВКА

        if self.selected:
            pygame.draw.rect(screen, (100, 100, 255), pygame.Rect(self.x * 60, self.y * 60, 60, 60))
            pygame.draw.rect(screen, B, pygame.Rect(self.x * 60 + 3, self.y * 60 + 3, 54, 54))
        else:
            pygame.draw.rect(screen, B, pygame.Rect(self.x * 60, self.y * 60, 60, 60))

        if self.color == "B":
            pygame.draw.circle(screen, GB, (self.x * 60 + 30, self.y * 60 + 30), 26)
            pygame.draw.circle(screen, B, (self.x * 60 + 30, self.y * 60 + 30), 24)

            if self.boost:
                pygame.draw.circle(screen, (60, 60, 90), (self.x * 60 + 30, self.y * 60 + 30), 14)
        elif self.color == "W":
            if self.boost:
                pygame.draw.circle(screen, W, (self.x * 60 + 30, self.y * 60 + 30), 26)
                pygame.draw.circle(screen, (200, 200, 180), (self.x * 60 + 30, self.y * 60 + 30), 24)
                pygame.draw.circle(screen, W, (self.x * 60 + 30, self.y * 60 + 30), 14)
            else:
                pygame.draw.circle(screen, GW, (self.x * 60 + 30, self.y * 60 + 30), 26)
                pygame.draw.circle(screen, W, (self.x * 60 + 30, self.y * 60 + 30), 24)


for i in range(1, 9):  # СОЗДАНИЕ КЛЕТОК
    for j in range(1, 9):
        if i % 2 == 0:
            if j % 2 == 1:
                board.append(cell(i, j))
        elif i % 2 == 1:
            if j % 2 == 0:
                board.append(cell(i, j))

def start_game ():
    for i in board:
        i.selected = False
        i.boost = False
        if i.x == 0 or i.x == 1:
            i.color = "W"
        elif i.x == 6 or i.x == 7:
            i.color = "B"
        else:
            i.color = ""

def search (mx, my):
    x = mx // 100
    y = my // 100
    for i in board:
        if i.x == x and i.y == y:
            return i
        else:
            return False


def update(): # ОБНОВЛЕНИЕ ЭКРАНА
    for i in board:
        i.render()
        pygame.display.update()


color = "W"

def main():
    start_game()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()


            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                search(mx, my)


        update()

main()