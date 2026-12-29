import os
import time
import random

# 어항 크기 설정
WIDTH = 50
HEIGHT = 15

# 물고기 데이터 (위치, 속도, 방향별 모양)
fishes = [
    {"x": 5, "y": 4, "dx": 1, "right": "><(((º>", "left": "<º)))><"},
    {"x": 35, "y": 8, "dx": -1, "right": "><>", "left": "<><"},
    {"x": 15, "y": 11, "dx": 1, "right": ">°))))彡", "left": "ミ((((°<"}
]

# 기포 리스트
bubbles = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_aquarium():
    # 빈 어항 그리드 생성
    grid = [[' ' for _ in range(WIDTH)] for _ in range(HEIGHT)]

    # 1. 수면 물결 그리기 (맨 윗줄)
    for x in range(WIDTH):
        grid[0][x] = '~' if (x + int(time.time() * 4)) % 2 == 0 else '-'

    # 2. 기포 생성 및 이동
    if random.random() < 0.3:  # 30% 확률로 새 기포 생성
        bubbles.append([random.randint(2, WIDTH - 3), HEIGHT - 2])

    for b in bubbles[:]:
        b[1] -= 1  # 위로 상승
        if b[1] <= 0:
            bubbles.remove(b)
        else:
            grid[b[1]][b[0]] = 'o' if b[1] % 2 == 0 else '°'

    # 3. 물고기 이동 및 그리기
    for f in fishes:
        sprite = f["right"] if f["dx"] > 0 else f["left"]
        f["x"] += f["dx"]

        # 벽에 닿으면 방향 전환
        if f["x"] <= 1:
            f["x"] = 1
            f["dx"] = 1
        elif f["x"] + len(sprite) >= WIDTH - 1:
            f["x"] = WIDTH - 1 - len(sprite)
            f["dx"] = -1

        # 그리드에 물고기 배치
        for i, char in enumerate(sprite):
            if 0 <= f["x"] + i < WIDTH:
                grid[f["y"]][f["x"] + i] = char

    # 4. 바닥 모래와 수초 그리기 (맨 아랫줄)
    for x in range(WIDTH):
        grid[HEIGHT - 1][x] = '='
    
    # 수초 위치 고정
    seaweeds = [6, 7, 25, 42, 43]
    for sx in seaweeds:
        grid[HEIGHT - 2][sx] = '(' if int(time.time() * 2) % 2 == 0 else ')'
        grid[HEIGHT - 3][sx] = ')' if int(time.time() * 2) % 2 == 0 else '('

    # 5. 화면 출력
    clear_screen()
    print("+" + "-" * WIDTH + "+")
    for row in grid:
        print("|" + "".join(row) + "|")
    print("+" + "-" * WIDTH + "+")
    print(" 종료하려면 Ctrl + C 를 누르세요.")

if __name__ == "__main__":
    try:
        while True:
            draw_aquarium()
            time.sleep(0.2)
    except KeyboardInterrupt:
        print("\n어항을 종료합니다.")
