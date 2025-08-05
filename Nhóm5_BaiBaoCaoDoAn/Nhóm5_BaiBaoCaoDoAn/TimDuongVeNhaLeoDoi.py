import pygame
import random
import heapq
import sys
import math
# Khởi tạo Pygame
pygame.init()

# Kích thước bản đồ và ô
print('Nhập kích thước bản đồ')
map_size = (int)(input())
cell_size = 40
map_width = map_height = map_size * cell_size

# Kích thước nhân vật, nhà và chướng ngại vật
object_size = 40

# Kích thước bảng chứa nút chức năng
function_panel_width = 200
function_panel_height = map_height

# Màu sắc
white = (255, 255, 255)
black = (0, 0, 0)

# Tạo bảng đồ
map_matrix = [[0] * map_size for _ in range(map_size)]

# Hàm random vị trí
def random_position(exclude=[]):
    pos = (random.randint(0, map_size - 1), random.randint(0, map_size - 1))
    while pos in exclude:
        pos = (random.randint(0, map_size - 1), random.randint(0, map_size - 1))
    return pos

# Khởi tạo Pygame window
screen = pygame.display.set_mode((map_width + function_panel_width, map_height))
pygame.display.set_caption("Game Tìm Đường Về Nhà")

# Load hình ảnh và gán kích thước
character_image = pygame.image.load(r'D:\HK5\tri tue nhan tao\GameTimDuongVeNha\Nhóm5_BaiBaoCaoDoAn\Nhóm5_BaiBaoCaoDoAn\nhanvat.png')
character_image = pygame.transform.scale(character_image, (object_size, object_size))

home_image = pygame.image.load(r'D:\HK5\tri tue nhan tao\GameTimDuongVeNha\Nhóm5_BaiBaoCaoDoAn\Nhóm5_BaiBaoCaoDoAn\Goal.jpg')
home_image = pygame.transform.scale(home_image, (object_size, object_size))

obstacle_image = pygame.image.load(r'D:\HK5\tri tue nhan tao\GameTimDuongVeNha\Nhóm5_BaiBaoCaoDoAn\Nhóm5_BaiBaoCaoDoAn\background.jpg')
obstacle_image = pygame.transform.scale(obstacle_image, (object_size, object_size))
# Global variables
character_pos = None
home_pos = None
obstacle_pos = [random_position([character_pos, home_pos]) for _ in range((map_size*map_size*30)//100)]

# Hàm vẽ bản đồ
def draw_map(path, obstacles, path_color=(184, 133, 40)):
    brown = (145, 93, 3)  # Màu nâu
    screen.fill(brown)
    # Vẽ chướng ngại vật
    for pos in obstacles:
        screen.blit(obstacle_image, (pos[0] * cell_size, pos[1] * cell_size))
    # Vẽ đường đi
    for pos in path:
        pygame.draw.rect(screen, path_color, (pos[0] * cell_size, pos[1] * cell_size, cell_size, cell_size))
    # Vẽ nhân vật và nhà
    if character_pos:
        screen.blit(character_image, (character_pos[0] * cell_size, character_pos[1] * cell_size))
    if home_pos:
        screen.blit(home_image, (home_pos[0] * cell_size, home_pos[1] * cell_size))

    # Vẽ lưới bản đồ
    for x in range(0, map_width, cell_size):
        pygame.draw.line(screen, black, (x, 0), (x, map_height))
    for y in range(0, map_height, cell_size):
        pygame.draw.line(screen, black, (0, y), (map_width, y))

#import random

# Hàm tìm đường bằng thuật toán Hill Climbing với khởi tạo ngẫu nhiên
def hill_climbing(start, goal, obstacles, max_restarts=10):
    best_path = None
    
    for _ in range(max_restarts):
        current = start
        path = [current]

        while current != goal:
            neighbors = get_neighbors(current, obstacles)
            next_step = min(neighbors, key=lambda n: heuristic(n, goal))

            if heuristic(next_step, goal) >= heuristic(current, goal):
                break  # Stop if the next step doesn't bring us closer to the goal

            current = next_step
            path.append(current)

        if not best_path or len(path) < len(best_path):
            best_path = path

        if current == goal:
            break  # Break if a solution is found

    return best_path



# Hàm lấy các ô láng giềng không có chướng ngại vật
def get_neighbors(pos, obstacles):
    neighbors = []
    for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        neighbor = (pos[0] + i, pos[1] + j)
        if 0 <= neighbor[0] < map_size and 0 <= neighbor[1] < map_size and neighbor not in obstacles:
            neighbors.append(neighbor)
    return neighbors

# Hàm heuristic để tính ước lượng khoảng cách từ một ô đến đích
def heuristic(pos, goal):
    return math.sqrt(abs(pos[0] - goal[0]) + abs(pos[1] - goal[1]))

# Định nghĩa biến toàn cục
at_home = False
time_at_home = 0
message_duration = 3000  # 3 seconds
# Đặt cả hai biến chọn tọa độ ở mức độ toàn cục
selecting_character = True
selecting_home = False
start_button_pressed = False

def game_loop():
    global character_pos
    global home_pos
    global obstacle_pos
    global at_home
    global time_at_home
    global selecting_character
    global selecting_home
    global start_button_pressed

    clock = pygame.time.Clock()
    running = True
    start_button_pressed = False
    moving = False
    move_speed = 2
    path = []

    font = pygame.font.Font(None, 36)
    start_button = pygame.Rect(map_width, map_height - 100, function_panel_width, 50)
    quit_button = pygame.Rect(map_width, map_height - 50, function_panel_width, 50)
    reset_button = pygame.Rect(map_width, map_height - 150, function_panel_width, 50)
    character_progress = 0.0  # Khởi tạo tiến trình của nhân vật
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                clicked_row = pos[1] // cell_size
                clicked_col = pos[0] // cell_size

                if selecting_character and 0 <= clicked_row < map_size and 0 <= clicked_col < map_size:
                    character_pos = (clicked_col, clicked_row)
                    selecting_character = False
                    selecting_home = True
                elif selecting_home and 0 <= clicked_row < map_size and 0 <= clicked_col < map_size:
                    home_pos = (clicked_col, clicked_row)
                    selecting_home = False
                if 0 <= clicked_row < map_size and 0 <= clicked_col < map_size:
                    if not selecting_character and not selecting_home:
                        if (clicked_col, clicked_row) not in [character_pos, home_pos]:
                            if map_matrix[clicked_row][clicked_col] == 0:
                                map_matrix[clicked_row][clicked_col] = 1
                                obstacle_pos.append((clicked_col, clicked_row))
                            else:
                                map_matrix[clicked_row][clicked_col] = 0
                                obstacle_pos.remove((clicked_col, clicked_row))

                   

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(event.pos):
                    start_button_pressed = True

                    if not home_pos or not character_pos:
                        show_message("Please select both character and home positions before starting.")
                        start_button_pressed = False
                    else:
                        at_home = False
                        path = hill_climbing(character_pos, home_pos, obstacle_pos)

                        # Check if the path is empty (no path found)
                        if not path:
                            show_message("Cannot find a path home!")

                elif quit_button.collidepoint(event.pos):
                    running = False

                # Thêm xử lý cho nút reset
                elif reset_button.collidepoint(event.pos):
                    reset_game()
                    path = []  # Reset đường đi

        draw_map(path, obstacle_pos, path_color=(184, 133, 40))

        pygame.draw.rect(screen, (0, 128, 255), start_button)
        start_text = font.render("Start", True, white)
        screen.blit(start_text, (map_width + function_panel_width // 2 - start_text.get_width() // 2, map_height - 90))

        pygame.draw.rect(screen, (255, 0, 0), quit_button)
        quit_text = font.render("Quit", True, white)
        screen.blit(quit_text, (map_width + function_panel_width // 2 - quit_text.get_width() // 2, map_height - 40))

        pygame.draw.rect(screen, (0, 255, 0), reset_button)
        reset_text = font.render("Reset", True, white)
        screen.blit(reset_text, (map_width + function_panel_width // 2 - reset_text.get_width() // 2, map_height - 140))

        # Inside the game loop
        if start_button_pressed and not at_home:
            if path:
                if not moving:
                    moving = True

                target_pos = path[0]
                dx = target_pos[0] * cell_size - character_pos[0] * cell_size
                dy = target_pos[1] * cell_size - character_pos[1] * cell_size

                distance = math.sqrt(dx**2 + dy**2)

                if distance > move_speed:
                    move_x = dx / distance * move_speed
                    move_y = dy / distance * move_speed
                    progress = move_speed / distance

                    # Update character's progress along the path
                    character_progress = min(1.0, character_progress + progress)

                    # Calculate the new character's position based on progress
                    new_character_pos = (
                        character_pos[0] + move_x * character_progress,
                        character_pos[1] + move_y * character_progress
                    )

                    # Round the new character's position to integers
                    character_pos = (round(new_character_pos[0]), round(new_character_pos[1]))
                else:
                    character_pos = (target_pos[0], target_pos[1])
                    path.pop(0)
                    character_progress = 0.0

                if not path and not moving:
                    at_home = True
                    start_button_pressed = False
                    time_at_home = pygame.time.get_ticks()
                    moving = False
                    character_progress = 0.0
                if not path:            
                    show_message("The character has come home!")      
        clock.tick(60)
        pygame.display.flip()
    pygame.quit()
    sys.exit()

def reset_game():
    global character_pos
    global home_pos
    global obstacle_pos
    global at_home
    global time_at_home
    global selecting_character
    global selecting_home
    global start_button_pressed

    character_pos = None
    home_pos = None
    obstacle_pos = [random_position([character_pos, home_pos]) for _ in range(30)]
    at_home = False
    time_at_home = 0
    character_progress = 0.0

    # Đặt lại giá trị của các biến chọn vị trí
    selecting_character = True
    selecting_home = False
    start_button_pressed = False

def show_message(message):
    font = pygame.font.Font(None, 36)
    text = font.render(message, True, white)
    screen.blit(text, (map_width // 2 - text.get_width() // 2, map_height // 2 - text.get_height() // 2))
    # Hiển thị thông báo trong một khoảng thời gian
    pygame.display.flip()
    pygame.time.delay(2500)
# Chạy game
game_loop()

