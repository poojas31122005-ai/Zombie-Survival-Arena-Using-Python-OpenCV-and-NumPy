import cv2
import numpy as np
import random
import time
import math

WIDTH = 1000
HEIGHT = 700

player_x = WIDTH // 2
player_y = HEIGHT // 2
player_radius = 20

score = 0
start_time = time.time()

coins = []
zombies = []

for i in range(5):
    coins.append({
        "x": random.randint(50, WIDTH-50),
        "y": random.randint(50, HEIGHT-50)
    })

for i in range(3):
    zombies.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(0, HEIGHT),
        "speed": 1.5
    })

def move_player(event, x, y, flags, param):
    global player_x, player_y

    if event == cv2.EVENT_MOUSEMOVE:
        player_x = x
        player_y = y

cv2.namedWindow("Zombie Survival")
cv2.setMouseCallback("Zombie Survival", move_player)

while True:

    frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    # Background Grid
    for x in range(0, WIDTH, 50):
        cv2.line(frame, (x,0), (x,HEIGHT), (30,30,30), 1)

    for y in range(0, HEIGHT, 50):
        cv2.line(frame, (0,y), (WIDTH,y), (30,30,30), 1)

    # Coins
    for coin in coins:

        cv2.circle(
            frame,
            (coin["x"], coin["y"]),
            10,
            (0,215,255),
            -1
        )

        dist = math.hypot(
            player_x - coin["x"],
            player_y - coin["y"]
        )

        if dist < 30:

            score += 1

            coin["x"] = random.randint(50, WIDTH-50)
            coin["y"] = random.randint(50, HEIGHT-50)

            if score % 5 == 0:
                zombies.append({
                    "x": random.randint(0, WIDTH),
                    "y": random.randint(0, HEIGHT),
                    "speed": 1.5 + score * 0.1
                })

    # Zombies Chase Player
    for z in zombies:

        dx = player_x - z["x"]
        dy = player_y - z["y"]

        distance = math.hypot(dx, dy)

        if distance != 0:
            z["x"] += dx / distance * z["speed"]
            z["y"] += dy / distance * z["speed"]

        cv2.circle(
            frame,
            (int(z["x"]), int(z["y"])),
            18,
            (0,0,255),
            -1
        )

        if distance < 35:

            cv2.putText(
                frame,
                "GAME OVER",
                (280,350),
                cv2.FONT_HERSHEY_SIMPLEX,
                2,
                (0,0,255),
                5
            )

            cv2.putText(
                frame,
                f"Final Score : {score}",
                (340,420),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,255,255),
                2
            )

            cv2.imshow("Zombie Survival", frame)
            cv2.waitKey(5000)
            cv2.destroyAllWindows()
            exit()

    # Player
    cv2.circle(
        frame,
        (player_x, player_y),
        player_radius,
        (0,255,0),
        -1
    )

    survival = int(time.time() - start_time)

    cv2.putText(
        frame,
        f"Score: {score}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Time: {survival}s",
        (20,80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        "Collect Coins & Escape Zombies",
        (300,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.imshow("Zombie Survival", frame)

    key = cv2.waitKey(16)

    if key == ord('q'):
        break

cv2.destroyAllWindows()