import random
random.seed(1)

class GamePole:
    
    EMOJIES_NUMBERS = ['0️⃣', '1️⃣', '2️⃣', ' 3️⃣', '4️⃣', '5️⃣', '6️⃣', '7️⃣', '8️⃣', '9️⃣', '🔟']

    __instance = None
    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance
    
    def __init__(self, N, M, total_mines):
        self.N = N
        self.M = M
        self.total_mines = total_mines
        self.__pole_cells = [[Cell() for k in range(M)] for i in range(N)]
        self.number_for_win = N * M - ((N + M) / 2)
        self.opened_cells = 0
        self.init_pole()
        
    @property
    def pole(self):
        return self.__pole_cells
    
    def count_mines(self, i, j):
        for h in range(i - 1, i + 2):
            if not (0 <= h < self.N):
                continue
            for q in range(j - 1, j + 2):
                if not (0 <= q < self.M):
                    continue
                self.__pole_cells[h][q].number += 1
    
    def init_pole(self):
        mines_pos = set()
        while len(mines_pos) < self.total_mines:
            i = random.randint(0, self.N - 1)
            j = random.randint(0, self.M - 1)
            if (i, j) not in mines_pos:
                mines_pos.add((i, j))
                self.__pole_cells[i][j].is_mine = True
                self.count_mines(i, j)
            
        
    def open_cell(self, i, j):
        if not (0 <= i < self.N and 0 <= j < self.M):
            raise IndexError('некорректные индексы i, j клетки игрового поля')
        self.__pole_cells[i][j].is_open = True
        if self.__pole_cells[i][j].number == 0 and self.__pole_cells[i][j].is_mine == False:
            self.rec_check(i, j)
        if self.__pole_cells[i][j].is_flag == True:
            self.__pole_cells[i][j].is_flag = False
        self.opened_cells += 1
        self.show_pole()
        
    def rec_check(self, i, j):
        for h in range(i - 1, i + 2):
            if not (0 <= h < self.N):
                continue
            for q in range(j - 1, j + 2):
                if not (0 <= q < self.M):
                    continue
                if self.__pole_cells[h][q].number == 0 and self.__pole_cells[h][q].is_open == False and self.__pole_cells[h][q].is_mine == False:
                    self.__pole_cells[h][q].is_open = True
                    self.opened_cells += 1
                    self.rec_check(h, q)
                if self.__pole_cells[h][q].number != 0 and self.__pole_cells[h][q].is_mine == False and self.__pole_cells[h][q].is_open == False:
                    self.__pole_cells[h][q].is_open = True
                    self.opened_cells += 1
        
    def show_pole(self):
        flag = False
        for k in self.__pole_cells:
            for i in k:
                if i.is_flag == True:
                    print('☑️ ', end=' ')
                elif bool(i):
                    print('🟨', end=' ')
                elif i.is_mine == True:
                    print('💣', end=' ')
                    flag = True
                else:
                    print(f'{self.EMOJIES_NUMBERS[i.number]} ', end=' ')
            print()
        if flag:
            raise ValueError('Вы наступили на мину. Игра окончена!')
        if self.opened_cells == self.number_for_win:
            raise ValueError('Вы победили!')
        
    def set_flag(self, i, j):
        if self.__pole_cells[i][j].is_open:
            raise ValueError('Невозможно отметить открытую клетку!')
        
        self.__pole_cells[i][j].is_flag = not self.__pole_cells[i][j].is_flag
        self.show_pole()
                    
      
class Descriptor:
    def __set_name__(self, owner, name):
        self.name = '_' + owner.__name__ + '__' + name
        self.owner = owner
        
    def __get__(self, instance, owner):
        return getattr(instance, self.name)
    
    def __set__(self, instance, value):
        if self.name == '_' + self.owner.__name__ + '__number' and type(value) != int:
            raise ValueError("недопустимое значение атрибута")
        elif type(value) != bool and self.name != '_' + self.owner.__name__ + '__number':
            raise ValueError("недопустимое значение атрибута")
        setattr(instance, self.name, value)
        
          
class Cell:
    is_mine = Descriptor()
    number = Descriptor()
    is_open = Descriptor()
    is_flag = Descriptor()
    def __init__(self):
        self.is_mine = False
        self.number = 0
        self.is_open = False
        self.is_flag = False
        
    def __bool__(self):
        return not self.is_open
    
    
a, b = 0
while a < 2 or b < 2 or a > 10 or b > 10:
    a, b = map(int, input('Введите размеры поля (высоту и ширину соотвецтвенно до 10 по каждой оси): ').split())
pole = GamePole(a, b, (a + b) / 2)
pole.show_pole()
while True:
    a, b = map(int, input('Введите номер клетки, в порядке (колонка, строка) начиная с (1, 1): ').split())
    action = input('Если хотите отметить или убрать флаг напишите \'1\' иначе \'0\': ')
    if action == '0':
        pole.open_cell(b - 1, a - 1)
    elif action == '1':
        pole.set_flag(b - 1, a - 1)
    else:
        print('Неверное значение, давайте еще раз!')
