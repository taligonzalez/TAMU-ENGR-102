# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names:        Mirella Rodriguez
#               Yarely Castillo
#               Natalie Gonzalez
#               Maria Montemayor
# Section:      517
# Assignment:   Project 417-517
# Date:         04 12 2023
#

#
# YOUR CODE HERE
#

import turtle
import time
import random

delay = 0.1
score = 0
high_score = 0
score2 = 0
high_score2 = 0


# display screen
window = turtle.Screen()
window.title("Snake Game")
window.bgcolor('blue')
window.setup(width=600, height=600)
window.tracer(0)


#setting up game elements

# player 1
player1 = turtle.Turtle()
player1.shape("square")
player1.color("white")
player1.penup()
player1.goto(-50, 0)
player1.direction = "Stop"

#player 2
player2 = turtle.Turtle()
player2.shape("square")
player2.color("black")
player2.penup()
player2.goto(50, 0)
player2.direction = "Stop"

#food
food = turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('red')
food.penup()
food.goto(0, 100)

#score for P1
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 250)
pen.write("P1_Score : 0 P1_High Score : 0   ", align="right",
    font=("candara", 14, "bold"))

#score for P2
pencil = turtle.Turtle()
pencil.speed(0)
pencil.shape("square")
pencil.color("white")
pencil.penup()
pencil.hideturtle()
pencil.goto(0, 250)
pencil.write("   P2_Score : 0 P2_High Score : 0", align="left",
    font=("candara", 14, "bold"))


# assigning key directions
def go_up():
  if player1.direction != "down":
    player1.direction = "up"


def go_down():
  if player1.direction != "up":
    player1.direction = "down"


def go_left():
  if player1.direction != "right":
    player1.direction = "left"


def go_right():
  if player1.direction != "left":
    player1.direction = "right"


def move():
  if player1.direction == "up":
    y = player1.ycor()
    player1.sety(y+20)
  if player1.direction == "down":
    y = player1.ycor()
    player1.sety(y-20)
  if player1.direction == "left":
    x = player1.xcor()
    player1.setx(x-20)
  if player1.direction == "right":
    x = player1.xcor()
    player1.setx(x+20)


def go_up2():
    if player2.direction != "down":
        player2.direction = "up"

def go_down2():
  if player2.direction != "up":
    player2.direction = "down"


def go_left2():
  if player2.direction != "right":
    player2.direction = "left"


def go_right2():
  if player2.direction != "left":
    player2.direction = "right"


def move2():
  if player2.direction == "up":
    y2 = player2.ycor()
    player2.sety(y2+20)
  if player2.direction == "down":
    y2 = player2.ycor()
    player2.sety(y2-20)
  if player2.direction == "left":
    x2 = player2.xcor()
    player2.setx(x2-20)
  if player2.direction == "right":
    x2= player2.xcor()
    player2.setx(x2+20)



window.listen()
window.onkeypress(go_up, "w")
window.onkeypress(go_down, "s")
window.onkeypress(go_left, "a")
window.onkeypress(go_right, "d")
window.onkey(go_up2, "Up")
window.onkey(go_down2, "Down")
window.onkey(go_left2, "Left")
window.onkey(go_right2, "Right")



#main code

segments = []
segments2 = []

while True:
  window.update()
  if player1.xcor() > 290 or player1.xcor() < -290 or player1.ycor() > 290 or player1.ycor() < -290:
    time.sleep(1)
    player1.goto(0, 0)
    player1.direction = "Stop"
    colors = random.choice(['red', 'blue', 'green'])
    shapes = random.choice(['square', 'circle'])
    for segment in segments:
      segment.goto(1000, 1000)
    segments.clear()
    score = 0
    delay = 0.1
    pen.clear()
    pen.write("P1_Score : {} P1_High Score : {}    ".format(
                score, high_score), align="right", font=("candara", 14, "bold"))
  if player1.distance(food) < 20:
    x = random.randint(-270, 270)
    y = random.randint(-270, 270)
    food.goto(x, y)

    # add tail
    new_segment = turtle.Turtle()
    new_segment.speed(0)
    new_segment.shape("square")
    new_segment.color("purple")
    new_segment.penup()
    segments.append(new_segment)
    delay -= 0.001
    score += 10
    if score > high_score:
      high_score = score
    pen.clear()
    pen.write("P1_Score : {} P1_High Score : {}    ".format(
                score, high_score), align="right", font=("candara", 14, "bold"))
  # head hitting tail
  for index in range(len(segments)-1, 0, -1):
    x = segments[index-1].xcor()
    y = segments[index-1].ycor()
    segments[index].goto(x, y)
  if len(segments) > 0:
    x = player1.xcor()
    y = player1.ycor()
    segments[0].goto(x, y)
  move()
  for segment in segments:
    if segment.distance(player1) < 20:
      time.sleep(1)
      player1.goto(0, 0)
      player1.direction = "stop"
      colors = random.choice(['red', 'blue', 'green'])
      shapes = random.choice(['square', 'circle'])
      for segment in segments:
        segment.goto(1000, 1000)
      segments.clear()

      score = 0
      delay = 0.1
      pen.clear()
      pen.write("P1_Score : {} P1_High Score : {} ".format(
                score, high_score), align="right", font=("candara", 14, "bold"))
  time.sleep(delay)


    ####Player 2

  if player2.xcor() > 290 or player2.xcor() < -290 or player2.ycor() > 290 or player2.ycor() < -290:
    time.sleep(1)
    player2.goto(0, 0)
    player2.direction = "Stop"
    colors = random.choice(['red', 'blue', 'green'])
    shapes = random.choice(['square', 'circle'])
    for segment2 in segments2:
      segment2.goto(1000, 1000)
    segments2.clear()
    score2 = 0
    delay = 0.1
    pencil.clear()
    pencil.write("   P2_Score : {} P2_High Score : {} ".format(
                score2, high_score2), align="left", font=("candara", 14, "bold"))
  if player2.distance(food) < 20:
    x = random.randint(-270, 270)
    y = random.randint(-270, 270)
    food.goto(x, y)

    # adding tails
    new_segment2 = turtle.Turtle()
    new_segment2.speed(0)
    new_segment2.shape("square")
    new_segment2.color("pink")
    new_segment2.penup()
    segments2.append(new_segment2)
    delay -= 0.001
    score2 += 10
    if score2 > high_score2:
      high_score2 = score2
    pencil.clear()
    pencil.write("   P2_Score : {} P2_High Score : {} ".format(
                score2, high_score2), align="left", font=("candara", 14, "bold"))

  
  #head hitting tail
  for index2 in range(len(segments2)-1, 0, -1):
    x = segments2[index2-1].xcor()
    y = segments2[index2-1].ycor()
    segments2[index2].goto(x, y)
  if len(segments2) > 0:
    x = player2.xcor()
    y = player2.ycor()
    segments2[0].goto(x, y)
  move2()
  for segment2 in segments2:
    if segment2.distance(player2) < 20:
      time.sleep(1)
      player2.goto(0, 0)
      player2.direction = "stop"
      colors = random.choice(['red', 'blue', 'green'])
      shapes = random.choice(['square', 'circle'])
      for segment2 in segments2:
        segment2.goto(1000, 1000)
      segments2.clear()

      score2 = 0
      delay = 0.1
      pencil.clear()
      pencil.write("   P2_Score : {} P2_High Score : {} ".format(
                score2, high_score2), align="left", font=("candara", 14, "bold"))
  time.sleep(delay)


window.mainloop()
