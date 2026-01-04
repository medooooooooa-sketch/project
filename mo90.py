#===================== ping Pong Game ============================
import turtle

#print(dir(turtle))
#print(help(turtle))
# 1- window setup

wn = turtle.Screen()
wn.title("Ping pong Game")
wn.bgcolor("black")
wn.setup(width=800, height=600)

#This function is used turtle animation on or off and set a delay for update drawings
wn.tracer(0)

# 2- Add game objects to the screen (Paddles and Ball)
# Paddle A
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.shapesize(stretch_wid=5,stretch_len=1)
paddle_a.color("blue")
paddle_a.penup()
paddle_a.goto(-350,0)

# Paddle B
paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.shapesize(stretch_wid=5,stretch_len=1)
paddle_b.color("red")
paddle_b.penup()
paddle_b.goto(350,0)

# Ball
ball= turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("orange")
ball.penup()
ball.goto(0,0)

ball.dx = 0.5
ball.dy = 0.5

# 6- Score
score_a = 0
score_b = 0
score = turtle.Turtle()
score.speed(0)
score.color("white")
score.penup()
score.hideturtle()
score.goto(0, 260)
score.write("Player A: 0 Player B: 0", align="center", font=("Courier", 24, "normal"))

# 3- Moving the Paddles
def paddle_a_move_up():
    y = paddle_a.ycor()
    y += 20
    paddle_a.sety(y)

def paddle_a_move_down():
    y = paddle_a.ycor()
    y -= 20
    paddle_a.sety(y)

def paddle_b_move_up():
    y = paddle_b.ycor()
    y += 20
    paddle_b.sety(y)

def paddle_b_move_down():
    y = paddle_b.ycor()
    y -= 20
    paddle_b.sety(y)

wn.listen()
wn.onkeypress(paddle_a_move_up, "w")
wn.onkeypress(paddle_a_move_down, "s")
wn.onkeypress(paddle_b_move_up, "Up")
wn.onkeypress(paddle_b_move_down, "Down")


# Main game Loop
while True:
    wn.update()


    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() - ball.dy)


# 5- Logic
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1

    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_a += 1
        score.clear()
        score.write(f"Player A: {score_a} Player B: {score_b}", align="center", font=("Courier", 24, "normal"))

    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_b+= 1
        score.clear()
        score.write(f"Player A: {score_a} Player B: {score_b}", align="center", font=("Courier", 24, "normal"))

    # Paddle And Ball Collision
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < paddle_b.ycor() + 40 and ball.ycor() > paddle_b.ycor() - 40):
        ball.setx(340)
        ball.dx *= -1

    if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < paddle_a.ycor() + 40 and ball.ycor() > paddle_a.ycor() - 40):
        ball.setx(-340)
        ball.dx *= -1