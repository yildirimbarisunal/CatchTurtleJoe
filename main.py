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
game_screen.title("Catch Joe")

#timer
timer_text = turtle.Turtle()
timer_text.color("black")
timer_text.penup()
timer_text.hideturtle()
timer_text.goto(0,280)
time_limit = 30
start_time = time.time()

game_stop = False

#scoreboard
score_board = turtle.Turtle()
score_board.color("black")
score_board.penup()
score_board.hideturtle()
score_board.goto(0,260)
game_score=0

#clicking score
def joe_scored(x,y):
    if game_stop == True:
        return
    else:
        global game_score
        game_score += 1
        score_board.clear()
        score_board.write(f"Score: {game_score}",False,"center",font=("Arial", 15, "bold"))

# joe movement
def joe_random_position():
    global game_stop
    if game_stop == True:
        joe.reset()
        return
    else:
        joe.goto(randint(-250,250),randint(-250,250))
        game_screen.ontimer(joe_random_position,750)
        game_screen.update()
#timer
def print_time():
    global game_stop
    if game_stop == True:
        return
    else:
        time_passed= int(time.time() - start_time)
        timer_text.clear()
        timer_text.write(f"Time left: {time_limit - time_passed} seconds",False,"center",font=("Arial", 24, "bold"))
        score_board.write(f"Score: {game_score}", False, "center", font=("Arial", 15, "bold"))
        game_screen.ontimer(print_time,1000)
        game_screen.update()

    if time_passed == time_limit:
        timer_text.clear()
        timer_text.write("GAME OVER!",False,"center", font=("Arial", 24, "bold"))
        game_stop = True


joe_random_position()
print_time()
game_screen.listen()
joe.onclick(joe_scored)
game_screen.update()
game_screen.mainloop()
