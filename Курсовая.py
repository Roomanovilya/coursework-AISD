# Шашки-самоеды
# Автор: Романов Илья
# Дата создания: 22.12.2024
# Назначение: Программа реализует игру в шашки-самоеды с возможностью входа и регистрации пользователей.

import pygame
import time

pygame.init()

screen = pygame.display.set_mode((1280,1000))
pygame.display.set_caption("Шашки-самоеды")

#изображения
bg = pygame.image.load("gg.jpg")
bg2 = pygame.image.load("gg2.jpg")
bg3 = pygame.image.load("gg3.jpg")

#шрифты
font = pygame.font.Font("gg1.ttf", 150)
font1 = pygame.font.Font("gg1.ttf", 100)
font2 = pygame.font.Font("gg1.ttf", 30)
font3 = pygame.font.Font(None, 60)
font4 = pygame.font.Font(None, 60)

#надписи
nad_1 = font.render('Шашки-самоеды',True,(0, 0, 0))
nad_1rect = nad_1.get_rect(center=(1280/2, 200))
nad_2 = font4.render('Авторизуйтесь',True,(255, 0, 0))
nad_2rect = nad_1.get_rect(center=(960, 400))
cnop_1 = font1.render('Играть',True,(0, 0, 0))
cnop1_r = cnop_1.get_rect(center=(1280/2, 500))
cnop_2 = font1.render('Выход',True,(0, 0, 0))
cnop2_r = cnop_2.get_rect(center=(1280/2, 700))
cnop_3 = font2.render('Вход/Регистрация',True,(0, 0, 0))
cnop3_r = cnop_3.get_rect(center=(1100,50))

a=0
login=''

# Функция для кодирования логина и пароля
def encode_data(data):
    return [ord(char) * 2 for char in data]

# Функция для декодирования логина и пароля
def decode_data(encoded_data):
    return ''.join([chr(code // 2) for code in encoded_data])

# Функция для сохранения данных в файл
def save_data(login, password):
    with open("user.txt", "a") as file:
        file.write(f"{login} {password}\n")

# Функция для проверки введенных данных
def check_data(login, password):
    try:
        with open("user.txt", "r") as file:
            for line in file:
                parts = line.split()
                if len(parts) == 2:
                    saved_login, saved_password = parts
                    if login == saved_login and password == saved_password:
                        return True
    except FileNotFoundError:
        pass
    return False

#окно входа/регистрации
def regis():
    global login ,a 
    font = pygame.font.Font("gg1.ttf", 40)

    label_login = font.render('Логин:', True, (0, 0, 0))
    label_password = font.render('Пароль:', True, (0, 0, 0))
    btn_register = font.render('Зарегистрироваться', True, (255, 255, 255))
    btn_login = font.render('Войти', True, (255, 255, 255))

    btn_register_rect = pygame.Rect(440, 450, 400, 60)  
    btn_login_rect = pygame.Rect(440, 350, 400, 60)  
    input_rect_login = pygame.Rect(440, 100, 400, 40)  
    input_rect_password = pygame.Rect(440, 200, 400, 40)  

    login_text = ''
    password_text = ''
    active_input = None
    color_active = pygame.Color('lightskyblue3')
    color_inactive = pygame.Color('gray15')
    color_login_input = color_inactive
    color_password_input = color_inactive
    notification_text = ''
    notification_time = 0  
    running = True
    
    while running:
        current_time = time.time()  

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return  
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if input_rect_login.collidepoint(event.pos):
                    active_input = 'login'
                    color_login_input = color_active  
                    color_password_input = color_inactive  
                elif input_rect_password.collidepoint(event.pos):
                    active_input = 'password'
                    color_password_input = color_active  
                    color_login_input = color_inactive  
                elif btn_register_rect.collidepoint(event.pos) :
                    if len(login_text) < 3 or len(password_text) < 4:
                        notification_text = 'Ошибка: Логин должен быть от 3 символов, пароль от 4 символов!'
                        notification_time = current_time
                    elif not login_text or not password_text:
                        notification_text = 'Ошибка: Пустое поле логина или пароля!'
                        notification_time = current_time
                    else:
                        encoded_login = encode_data(login_text)
                        encoded_password = encode_data(password_text)
                        save_data(''.join(map(str, encoded_login)), ''.join(map(str, encoded_password)))
                        notification_text = 'Логин и пароль сохранены!'
                        notification_time = current_time  
                        login_text = ''
                        password_text = ''
                elif btn_login_rect.collidepoint(event.pos):
                    if not login_text or not password_text :
                        notification_text = 'Ошибка: Пустое поле логина или пароля!'
                        notification_time = current_time
                    else:
                        encoded_login = encode_data(login_text)
                        encoded_password = encode_data(password_text)
                        if check_data(''.join(map(str, encoded_login)), ''.join(map(str, encoded_password))):
                            notification_text = 'Принято!'
                            login = login_text
                            a=0
                            running = False
                        else:
                            notification_text = 'Неправильный логин или пароль'
                        notification_time = current_time 
                        login_text = ''
                        password_text = ''

            elif event.type == pygame.KEYDOWN:
                if active_input == 'login':
                    if event.key == pygame.K_BACKSPACE:
                        login_text = login_text[:-1]
                    elif len(login_text) < 8 :  
                        login_text += event.unicode
                elif active_input == 'password':
                    if event.key == pygame.K_BACKSPACE:
                        password_text = password_text[:-1]
                    elif len(password_text) < 16 :  
                        password_text += event.unicode
                    

        if current_time - notification_time > 2:
            notification_text = ''  
            
        screen.fill((255, 255, 255))
        screen.blit(label_login, ((1280 - label_login.get_width()) // 2, 50))
        screen.blit(label_password, ((1280 - label_password.get_width()) // 2, 150))
        
        pygame.draw.rect(screen, color_login_input, input_rect_login, 2)
        pygame.draw.rect(screen, color_password_input, input_rect_password, 2)

        txt_surface_login = font.render(login_text, True, (0, 0, 0))
        txt_surface_password = font.render(password_text, True, (0, 0, 0))

        screen.blit(txt_surface_login, (input_rect_login.x + 5, input_rect_login.y + 5))
        screen.blit(txt_surface_password, (input_rect_password.x + 5, input_rect_password.y + 5))

        pygame.draw.rect(screen, (0, 0, 128), btn_login_rect)  
        screen.blit(btn_login, (btn_login_rect.x + (400 - btn_login.get_width()) // 2, btn_login_rect.y + 10))
        
        pygame.draw.rect(screen, (0, 128, 0), btn_register_rect)  
        screen.blit(btn_register, (btn_register_rect.x + (400 - btn_register.get_width()) // 2, btn_register_rect.y + 10))

        if notification_text:
            notification_surface = font.render(notification_text, True, (0, 0, 0))
            screen.blit(notification_surface, ((1280 - notification_surface.get_width()) // 2, 700))

        pygame.display.update()
    glaw()

#захват
def capture_piece(board, from_row, from_col, to_row, to_col):
    captured_row = (from_row + to_row) // 2
    captured_col = (from_col + to_col) // 2
    if abs(from_row - to_row) > 1 or abs(from_col - to_col) > 1:
        step_row = (to_row - from_row) // abs(to_row - from_row)
        step_col = (to_col - from_col) // abs(to_col - from_col)
        r, c = from_row + step_row, from_col + step_col
        while r != to_row or c != to_col:
            if board[r][c] in [1, 2, 3, 4]:  
                board[r][c] = 0  
            r += step_row
            c += step_col


# Генерация начальной доски
def create_checkers_board():
    board = [[0] * 8 for _ in range(8)]
    for row in range(3):  
        for col in range(8):
            if (row + col) % 2 == 1:
                board[row][col] = 2  
    for row in range(5, 8):  
        for col in range(8):
            if (row + col) % 2 == 1:
                board[row][col] = 1  
    return board

#отрисовка шашек        
def draw_checkers(board, highlighted_moves=None):
    for row in range(8):
        for col in range(8):
            x = 256 + col * 96
            y = 96 + row * 96
            if board[row][col] == 1:  
                pygame.draw.circle(screen, (255, 255, 255), (x + 96 // 2, y + 96 // 2), 32)
            elif board[row][col] == 2:  
                pygame.draw.circle(screen, (0, 0, 0), (x + 96 // 2, y + 96 // 2), 32)
            elif board[row][col] == 3:  
                pygame.draw.rect(screen, (255, 255, 255), (x + 96 // 4, y + 96 // 4, 48, 48), 42)    
            elif board[row][col] == 4:  
                pygame.draw.rect(screen, (0, 0, 0), (x + 96 // 4, y + 96 // 4, 48, 48), 42)    

            if highlighted_moves and (row, col) in highlighted_moves:
                pygame.draw.circle(screen, (50, 200, 50), (x + 96 // 2, y + 96 // 2), 10)

#ходы
def get_possible_moves(board, row, col, current_player):
    moves = []
    captures = []  
    directions = []

    if board[row][col] == 1:  
        directions = [(-1, -1), (-1, 1)]  
    elif board[row][col] == 2:  
        directions = [(1, -1), (1, 1)]  
    elif board[row][col] in [3, 4]:  
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]  


    for dr, dc in directions:
        r, c = row + dr, col + dc
        while 0 <= r < 8 and 0 <= c < 8:
            if board[r][c] == 0: 
                moves.append((r, c))
            elif (board[r][c] in [1, 3] and board[row][col] in [2, 4]) or \
                 (board[r][c] in [2, 4] and board[row][col] in [1, 3]):
                rr, cc = r + dr, c + dc
                if 0 <= rr < 8 and 0 <= cc < 8 and board[rr][cc] == 0:
                    captures.append((rr, cc)) 
                break
            elif (board[r][c] in [1, 3] and board[row][col] in [1, 3]) or \
                 (board[r][c] in [2, 4] and board[row][col] in [2, 4]):
                rr, cc = r + dr, c + dc
                if 0 <= rr < 8 and 0 <= cc < 8 and board[rr][cc] == 0:
                    moves.append((rr, cc))  
                break
            else:
                break
            if board[row][col] not in [3, 4]:  
                break
            r += dr
            c += dc


        if board[row][col] not in [3, 4]:  
            r, c = row - dr, col - dc  
            while 0 <= r < 8 and 0 <= c < 8:    
                if (board[r][c] in [1, 3] and board[row][col] in [2, 4]) or \
                     (board[r][c] in [2, 4] and board[row][col] in [1, 3]):
                    rr, cc = r - dr, c - dc
                    if 0 <= rr < 8 and 0 <= cc < 8 and board[rr][cc] == 0:
                        captures.append((rr, cc))  
                    break
                elif (board[r][c] in [1, 3] and board[row][col] in [1, 3]) or \
                     (board[r][c] in [2, 4] and board[row][col] in [2, 4]):
                    rr, cc = r - dr, c - dc
                    if 0 <= rr < 8 and 0 <= cc < 8 and board[rr][cc] == 0:
                        moves.append((rr, cc))  
                    break
                else:
                    break
                if board[row][col] not in [3, 4]:  
                    break
                r -= dr
                c -= dc

    if captures:
        return captures
    else:
        return moves  
#победа
def check_winner(board):
    white_pieces = black_pieces = 0
    for row in range(8):
        for col in range(8):
            if board[row][col] in [1, 3]:  
                white_pieces += 1
            elif board[row][col] in [2, 4]:  
                black_pieces += 1

    if white_pieces == 0:
        return "Черные выиграли!"
    elif black_pieces == 0:
        return "Белые выиграли!"
    return None

#дамка 
def promote_to_queen(board, row, col):
    if row == 0 and board[row][col] == 1:  
        board[row][col] = 3  
    elif row == 7 and board[row][col] == 2:  
        board[row][col] = 4  

#основа
def main():
    board = create_checkers_board()
    selected_piece = None
    highlighted_moves = []
    screen.blit(bg3, (0, 0))
    running = True
    while running:
        screen.blit(bg2, (210, 50))
        draw_checkers(board, highlighted_moves)
        pygame.display.update()

        winner = check_winner(board)
        if winner:
                font_winner = pygame.font.Font(None, 150)
                winner_text = font_winner.render(winner, True, (0, 0, 0))
                winner_rect = winner_text.get_rect(center=(1280 / 2, 500))
                screen.blit(winner_text, winner_rect)
                pygame.display.update()
                running = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                col = (mouse_x - 256) // 96
                row = (mouse_y - 96) // 96

                if 0 <= row < 8 and 0 <= col < 8:
                    if selected_piece is None:
                        if board[row][col] != 0:
                            selected_piece = (row, col)
                            highlighted_moves = get_possible_moves(board, row, col, None)
                    else:
                        if (row, col) in highlighted_moves:
                            board[row][col] = board[selected_piece[0]][selected_piece[1]]
                            board[selected_piece[0]][selected_piece[1]] = 0
                            promote_to_queen(board, row, col)
                            if abs(row - selected_piece[0]) > 1 or abs(col - selected_piece[1]) > 1:
                                capture_piece(board, selected_piece[0], selected_piece[1], row, col)
                        selected_piece = None
                        highlighted_moves = []
                        
#меню                       
def glaw():
    global a, login
    cnop_4 = font2.render(login,True,(0, 0, 0))
    cnop4_r = cnop_4.get_rect(center=(1100,50))
    running = True
    b=0
    while running:
        if a == 0:
            mouse = pygame.mouse.get_pos()
            screen.blit(bg, (0, 0))
            pygame.draw.rect(screen, (205, 133, 63), (490, 425, 300, 140), 100)
            fona = pygame.draw.rect(screen, (139, 69, 19), (490, 425, 300, 140), 10)
            pygame.draw.rect(screen, (205, 133, 63), (490, 620, 300, 140), 100)
            fona1 = pygame.draw.rect(screen, (139, 69, 19), (490, 620, 300, 140), 10)
            pygame.draw.rect(screen, (205, 133, 63), (977, 14, 250, 70), 100)
            fona1a = pygame.draw.rect(screen, (139, 69, 19), (977, 14, 250, 70), 5)
            screen.blit(nad_1, nad_1rect)
            screen.blit(cnop_1, cnop1_r)
            screen.blit(cnop_2, cnop2_r)
            if not login:
                screen.blit(cnop_3, cnop3_r)
            else:
                screen.blit(cnop_4, cnop4_r)
            if b > time.time():
                screen.blit(nad_2, nad_2rect)
        if a == 0 and fona.collidepoint(mouse) and pygame.mouse.get_pressed()[0] :
            if not login:  
                b=time.time()+1
            else:
                a = 1
                main()
                running = False
        if a == 0 and fona.collidepoint(mouse):
            pygame.draw.rect(screen, (255, 255, 255), (490, 425, 300, 140), 10)
        elif  a == 0 and fona1.collidepoint(mouse) == False :
            pygame.draw.rect(screen, (139, 69, 19), (490, 425, 300, 140), 10)
        if a == 0 and fona1.collidepoint(mouse) and pygame.mouse.get_pressed()[0] :
            running = False
            pygame.quit()
        if a == 0 and fona1.collidepoint(mouse) :
            pygame.draw.rect(screen, (255, 255, 255), (490, 620, 300, 140), 10)
        elif a == 0 and fona1.collidepoint(mouse) == False :
            pygame.draw.rect(screen, (139, 69, 19), (490, 620, 300, 140), 10)
        if a == 0 and fona1a.collidepoint(mouse) and pygame.mouse.get_pressed()[0] :
            if not login:
                a=1
                regis()
                running = False
                
        if a == 0 and fona1a.collidepoint(mouse) and not login:
            pygame.draw.rect(screen, (255, 255, 255), (977, 14, 250, 70), 5)
        elif a == 0 and fona1.collidepoint(mouse) == False :
            pygame.draw.rect(screen, (139, 69, 19), (977, 14, 250, 70), 5)

        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                running = False
                pygame.quit()
        pygame.display.update()
glaw()
