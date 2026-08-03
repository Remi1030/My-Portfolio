import turtle
import time
import random
# --- Setup ---

print('Get ready for more games with Carrot Madness, a tv show that introduces fun games made from pure python. Introducing... Snakes and Ladders!')
# time.sleep(6)
print("Mini Tutorial: to roll the dice, you must press on the screen, after that your meeple will start moving and depending on your luck, you may land on a snake or a ladder! If you land on a ladder, guess what? It's your lucky day because you get to skip past everyone. BEWARE of the snakes! However, you must land on the very beginning of the object or else it will not count...")
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.register_shape("meeple.gif")
screen.bgpic("board.png")  

player = turtle.Turtle()
player.shape("meeple.gif")
player.penup()
player.speed(3)



# --- Grid Setup ---
tile_size = 49

# --- New code starts here ---

# starting tile
current_tile = 1

# function to calculate position dynamically(cartesian plane)
start_x = -225
start_y = -225

def get_position(tile):
    row = tile // 10
    col = tile % 10
    if row % 2 == 1:
        col = 9 - col
    x = start_x + col * tile_size 
    y = start_y + row * tile_size
    return x, y

# move player to starting tile
x, y = get_position(0)
player.goto(x, y)

# --- step-by-step movement function ---
def move_steps(steps):
    global current_tile
    step = 0
    while step < steps:

        if current_tile < 100:

            # Turn left on these tiles
            if current_tile == 10 or current_tile == 11:
                player.left(90)
            if current_tile == 30 or current_tile == 31:
                player.left(90)
            if current_tile == 50 or current_tile == 51:
                player.left(90)
            if current_tile == 70 or current_tile == 71:
                player.left(90)
            if current_tile == 90 or current_tile == 91:
                player.left(90)

            # Turn right on these tiles    
            if current_tile == 20 or current_tile == 21:
                player.right(90)
            if current_tile == 40 or current_tile == 41:
                player.right(90)
            if current_tile == 60 or current_tile == 61:
                player.right(90)
            if current_tile == 80 or current_tile == 81:
                player.right(90)

            player.forward(49)
            current_tile += 1
            step = step + 1   

    # Handle all the ladders
    if current_tile == 2:
        player.goto(-127, -127)
        current_tile = 23
    if current_tile == 8:
        player.setheading(180)
        player.goto(69, -78)
        current_tile = 34
    if current_tile == 20:
        player.setheading(180)
        player.goto(-78, 118)
        current_tile = 77 
    if current_tile == 32:
        player.setheading(0)
        player.goto(118, 69)
        current_tile = 68
    if current_tile == 41:
        player.setheading(180)
        player.goto(-176, 118)
        current_tile = 79
    if current_tile == 74:
        player.setheading(0)
        player.goto(118, 167)
        current_tile = 88
    if current_tile == 85:
        player.setheading(180)
        player.goto(20, 216)
        current_tile = 95   
    if current_tile == 82:
        player.setheading(180)
        player.goto(-225, 216)
        current_tile = 100

    # Handle the snakes
    if current_tile == 47:
        player.setheading(0)
        player.goto(-29, -225)
        current_tile = 5
    if current_tile == 29:
        player.setheading(0)
        player.goto(167, -225)
        current_tile = 9
    if current_tile == 38:
        player.setheading(180)
        player.goto(20, -176)
        current_tile = 15
    if current_tile == 53:
        player.setheading(180)
        player.goto(118, -78)
        current_tile = 33
    if current_tile == 62:
        player.setheading(180)
        player.goto(-78, -78)
        current_tile = 37
    if current_tile == 86:
        player.setheading(180)
        player.goto(69, 20)
        current_tile = 54
    if current_tile == 92:
        player.setheading(0)
        player.goto(216, 69)
        current_tile = 70
    if current_tile == 97:
        player.setheading(0)
        player.goto(-29, -127)
        current_tile = 25

    # WIN CHECK 
    if current_tile >= 100:
        print('You have officially beat the game!')
        

def dice(x, y):
    roll = random.randint(1, 6)
    move_steps(roll)
    print('You moved', roll, "spaces!")
    
    player.write("Here is your meeple!")
screen.onclick(dice)

turtle.done()










