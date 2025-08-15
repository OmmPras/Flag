import turtle
import math
import time

# ---------------- CONFIG ----------------
BG_COLOR = "black"
FLAG_WIDTH = 240
FLAG_HEIGHT = 120
STRIPE_HEIGHT = FLAG_HEIGHT // 3
POLE_HEIGHT = 260
ANIMATION_SPEED = 0.05   # lower = slower

# Colors
SAFFRON = "#FF9933"
WHITE   = "#FFFFFF"
GREEN   = "#138808"
NAVY    = "#000080"

# ---------------- SETUP ----------------
screen = turtle.Screen()
screen.title("Indian Flag - Waving Effect")
screen.setup(width=900, height=600)
screen.bgcolor(BG_COLOR)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# ---------------- FUNCTIONS ----------------
def draw_stripe(x, y, color, stripe_height, wave_offset):
    """Draw one horizontal waving stripe"""
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.color(color)
    pen.begin_fill()
    
    for i in range(FLAG_WIDTH + 1):
        # sine wave for waving
        wave = math.sin((i + wave_offset) * 0.08) * 8
        pen.goto(x + i, y - wave)
    pen.goto(x + FLAG_WIDTH, y - stripe_height)
    
    for i in range(FLAG_WIDTH, -1, -1):
        wave = math.sin((i + wave_offset) * 0.08) * 8
        pen.goto(x + i, y - stripe_height - wave)
    
    pen.goto(x, y)
    pen.end_fill()

def draw_chakra(cx, cy, radius, wave_offset):
    """Draw Ashoka Chakra at waving position"""
    chakra = turtle.Turtle()
    chakra.hideturtle()
    chakra.speed(0)
    chakra.color(NAVY)
    chakra.penup()
    chakra.goto(cx, cy)
    chakra.pendown()
    
    chakra.circle(radius)  # outer circle
    
    for i in range(24):
        angle = 360/24 * i
        x = cx + radius * math.cos(math.radians(angle))
        y = cy + radius * math.sin(math.radians(angle))
        chakra.penup()
        chakra.goto(cx, cy)
        chakra.pendown()
        chakra.goto(x, y)

# ---------------- MAIN LOOP ----------------
pole = turtle.Turtle()
pole.hideturtle()
pole.width(6)
pole.color("white")
pole.penup()
pole.goto(-300, -150)
pole.pendown()
pole.setheading(90)
pole.forward(POLE_HEIGHT)

offset = 0
while True:
    pen.clear()
    
    # Base positions of stripes
    top_y = 50
    middle_y = top_y - STRIPE_HEIGHT
    bottom_y = middle_y - STRIPE_HEIGHT
    
    # Draw stripes with waving
    draw_stripe(-294, top_y, SAFFRON, STRIPE_HEIGHT, offset)
    draw_stripe(-294, middle_y, WHITE, STRIPE_HEIGHT, offset)
    draw_stripe(-294, bottom_y, GREEN, STRIPE_HEIGHT, offset)
    
    # Chakra in center stripe
    draw_chakra(-294 + FLAG_WIDTH//2, middle_y - STRIPE_HEIGHT//2, 20, offset)
    
    offset += 3
    time.sleep(ANIMATION_SPEED)

turtle.done()
