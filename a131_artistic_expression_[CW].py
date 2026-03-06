import turtle
import math
import time

# --- Colors ---
C_BORDER = "#d9d5b2"
C_FRAME_GOLD = "#b5a642"
C_ROSE_RED = "#b91d1d"
C_LEAF_G = "#76d672"  
C_STEM_G = "#2d7a31"  
C_BLUE_L = "#5bc0eb"  
C_BLUE_M = "#0077b6"  
C_BLUE_D = "#023e8a"  
C_LEAD = "#1a1a1a"    

screen = turtle.Screen()
screen.setup(600, 750)
screen.bgcolor(C_BORDER)
screen.tracer(0)

# --- NAME FEATURE ---
player_name = screen.textinput("Stained Glass Rose", "Enter your name:")
if not player_name:
    player_name = "The Artist"

bg = turtle.Turtle()
bg.hideturtle()

# This turtle will show the countdown numbers
text_turtle = turtle.Turtle()
text_turtle.hideturtle()
text_turtle.penup()

player = turtle.Turtle()
player.penup()
player.setheading(90)
player.hideturtle()

def draw_shard_static(points, color, thickness=6, target_turtle=bg):
    target_turtle.pensize(thickness)
    target_turtle.penup()
    target_turtle.goto(points[0])
    target_turtle.pendown()
    target_turtle.color(C_LEAD, color)
    target_turtle.begin_fill()
    for point in points[1:]:
        target_turtle.goto(point)
    target_turtle.goto(points[0])
    target_turtle.end_fill()

def get_leaf_points(heading):
    temp = turtle.Turtle()
    temp.hideturtle()
    temp.penup()
    temp.setheading(heading)
    pts = [(0,0)]
    for _ in range(10):
        temp.circle(100, 7)
        pts.append(temp.pos())
    temp.left(100)
    for _ in range(10):
        temp.circle(100, 7)
        pts.append(temp.pos())
    return pts

def setup_background():
    bg.clear()
    # 1. GOLDEN BORDER
    draw_shard_static([(-170, 270), (170, 270), (170, 250), (-170, 250)], C_FRAME_GOLD)
    draw_shard_static([(-170, -250), (170, -250), (170, -270), (-170, -270)], C_FRAME_GOLD)
    draw_shard_static([(-170, 270), (-150, 270), (-150, -270), (-170, -270)], C_FRAME_GOLD)
    draw_shard_static([(150, 270), (170, 270), (170, -270), (150, -270)], C_FRAME_GOLD)

    # 2. BLUE BACKGROUND PANES
    panes = [
        ([(-150, 250), (-80, 250), (-80, 150), (-150, 150)], C_BLUE_M),
        ([(-80, 250), (-30, 250), (-30, 150), (-80, 150)], C_BLUE_D),
        ([(-30, 250), (30, 250), (30, 150), (-30, 150)], C_BLUE_L),
        ([(30, 250), (80, 250), (80, 150), (30, 150)], C_BLUE_M),
        ([(80, 250), (150, 250), (150, 150), (80, 150)], C_BLUE_D),
        ([(-150, 150), (-80, 150), (-150, 0)], C_BLUE_L),
        ([(-80, 150), (-80, 0), (-150, 0)], C_BLUE_M),
        ([(150, 150), (80, 150), (150, 0)], C_BLUE_D),
        ([(80, 150), (80, 0), (150, 0)], C_BLUE_M),
        ([(-150, 0), (-80, 0), (-150, -150)], C_BLUE_M),
        ([(-80, 0), (-80, -250), (-150, -250), (-150, -150)], C_BLUE_L),
        ([(80, 0), (150, 0), (150, -150)], C_BLUE_L),
        ([(80, 0), (80, -250), (150, -250), (150, -150)], C_BLUE_D),
        ([(-80, 0), (80, 0), (80, -250), (-80, -250)], C_BLUE_M),
        ([(-80, 0), (-80, 150), (80, 150), (80, 0)], C_BLUE_D)
    ]
    for pts, col in panes:
        draw_shard_static(pts, col)

    # 3. BLACK OUTLINE
    bg.penup(); bg.goto(-172, 272); bg.setheading(0); bg.pendown()
    bg.pensize(10); bg.color(C_LEAD)
    for _ in range(2):
        bg.forward(344); bg.right(90)
        bg.forward(544); bg.right(90)
    screen.update()

# --- Shapes ---
def get_base_points():
    return [(100 * math.cos(math.radians(d)), 100 * math.sin(math.radians(d))) for d in range(180, 361, 10)]

def get_top_points():
    return [(50 * math.cos(math.radians(d)), 50 * math.sin(math.radians(d))) for d in range(0, 181, 10)]

puzzle_pieces = [
    ([(-8, -150), (8, -150), (8, 150), (-8, 150)], 0, -100, "Stem", C_STEM_G),
    (get_leaf_points(-50), 2, -110, "RightLeaf", C_LEAF_G),
    (get_leaf_points(130), -2, -50, "LeftLeaf", C_LEAF_G),
    (get_base_points(), 0, 130, "RoseBase", C_ROSE_RED),
    (get_top_points(), 0, 130, "RoseTop", C_ROSE_RED),
    ([(-85, -60), (-10, -110), (-65, 40)], 0, 130, "LeftPetal", C_ROSE_RED),
    ([(85, -60), (10, -110), (65, 40)], 0, 130, "RightPetal", C_ROSE_RED)
]

current_idx = 0

def show_preview_and_countdown():
    setup_background()
    # Draw completed pieces temporarily for the preview
    for pts, hx, hy, name, col in puzzle_pieces:
        draw_shard_static([(p[0]+hx, p[1]+hy) for p in pts], col)
    
    # Countdown
    for i in range(5, 0, -1):
        text_turtle.clear()
        text_turtle.goto(0, 280)
        text_turtle.color("midnightblue")
        text_turtle.write(f"Memorize! Game starts in: {i}", align="center", font=("Courier", 18, "bold"))
        screen.update()
        time.sleep(1)
    
    text_turtle.clear()
    setup_background() # Redraw only background to hide pieces
    player.showturtle()
    start_piece()

def start_piece():
    global current_idx
    if current_idx < len(puzzle_pieces):
        pts, hx, hy, name, col = puzzle_pieces[current_idx]
        screen.register_shape(name, tuple(pts))
        player.shape(name)
        player.color(C_LEAD, col)
        player.goto(220, 0)
        screen.update()
    else:
        player.hideturtle()
        bg.penup(); bg.goto(0, -310); bg.color(C_LEAD)
        # --- CUSTOM NAME MESSAGE ---
        bg.write(f"{player_name}'s Rose", align="center", font=("Courier", 20, "bold"))
        screen.update()

def check_snap():
    global current_idx
    pts, hx, hy, name, col = puzzle_pieces[current_idx]
    if player.distance(hx, hy) < 30:
        player.goto(hx, hy)
        draw_shard_static([(p[0]+hx, p[1]+hy) for p in pts], col)
        current_idx += 1
        start_piece()

def up(): player.sety(player.ycor() + 20); check_snap(); screen.update()
def down(): player.sety(player.ycor() - 20); check_snap(); screen.update()
def left(): player.setx(player.xcor() - 20); check_snap(); screen.update()
def right(): player.setx(player.xcor() + 20); check_snap(); screen.update()

screen.listen()
screen.onkeypress(up, "Up")
screen.onkeypress(down, "Down")
screen.onkeypress(left, "Left")
screen.onkeypress(right, "Right")

# Start sequence
show_preview_and_countdown()
screen.mainloop()