import time
import turtle
from random import randint

# turtle joe
joe = turtle.Turtle()
joe.shape("turtle")
joe.color("green")
joe.penup()

#game screen
game_screen = turtle.Screen()
game_screen.bgcolor("light blue")
game_screen.tracer(0)

#timer
timer_text = turtle.Turtle()
timer_text.color("black")
timer_text.penup()
timer_text.hideturtle()
timer_text.goto(0,280)
time_limit = 10
start_time = time.time()
game_stop = False
# joe movement
def joe_random_position():
    global game_stop
    if game_stop == True:
        joe.reset()
        return
    else:
        joe.goto(randint(-250,250),randint(-250,250))
        game_screen.ontimer(joe_random_position,1000)
        game_screen.update()

def print_time():
    global game_stop
    if game_stop == True:
        return
    else:
        time_passed= int(time.time() - start_time)
        timer_text.clear()
        timer_text.write(f"Time left: {time_limit - time_passed} seconds",False,"center",font=("Arial", 24, "bold"))
        game_screen.ontimer(print_time,1000)
        game_screen.update()

    if time_passed == time_limit:
        timer_text.clear()
        timer_text.write("GAME OVER!",False,"center", font=("Arial", 24, "bold"))
        game_stop = True

joe_random_position()
print_time()
game_screen.update()
game_screen.mainloop()
