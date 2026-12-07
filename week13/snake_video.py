import turtle
import time
import random

delay=0.1
score=0
high_score=0
wn=turtle.Screen()
wn.title('Snake Game (2-players)')
wn.bgcolor('blue')
wn.setup(width=600, height=600)
wn.tracer(0)

head = turtle.Turtle()
head.speed(0)
head.shape('square')
head.color('black')
head.pu()
head.goto(-100,0)
head.direction="stop"

head2 = turtle.Turtle()
head2.speed(0)
head2.shape('square')
head2.color('pink')
head2.pu()
head2.goto(100,0)
head2.direction="stop"

food=turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('red')
food.pu()
food.goto(0,100)


segments=[]
segments2=[]


pen=turtle.Turtle()
pen.speed(0)
pen.shape('square')
pen.color('white')
pen.pu()
pen.ht()
pen.goto(0,260)
pen.write('Score: 0 High Score: 0', align='center', font=('Arial',30, 'normal'))


def goup():
  if head.direction != 'down':
    head.direction = 'up'
def godown():
  if head.direction != 'up':
    head.direction = 'down'
def goleft():
  if head.direction != 'right':
    head.direction = 'left'
def goright():
  if head.direction != 'left':
    head.direction = 'right'
def move():
  if head.direction == 'up':
    y = head.ycor()
    head.sety(y-20)
  if head.direction == 'down':
    y = head.ycor()
    head.sety(y-20)
  if head.direction == 'left':
    y = head.xcor()
    head.setx(x-20)
  if head.direction == 'right':
    y = head.xcor()
    head.setx(x+20)



def goup2():
  if head2.direction != 'down':
    head2.direction = 'up'
def godown2():
  if head2.direction != 'up':
    head2.direction = 'down'
def goleft2():
  if head2.direction != 'right':
    head2.direction = 'left'
def goright2():
  if head2.direction != 'left':
    head2.direction = 'right'
def move2():
  if head2.direction == 'up':
    y = head2.ycor()
    head2.sety(y+20)
  if head2.direction == 'down':
      y = head2.ycor()
      head2.sety(y-20)
  if head2.direction == 'left':
      x = head2.xcor()
      head2.setx(x-20)
  if head2.direction == 'right':
      x = head2.xcor()
      head2.setx(x+20)
wn.listen()
wn.onkeypress(goup,'w')
wn.onkeypress(godown,'s')
wn.onkeypress(goleft,'a')
wn.onkeypress(goright,'d')

wn.onkeypress(goup2,'Up')
wn.onkeypress(godown2,'Down')
wn.onkeypress(goleft2,'Left')
wn.onkeypress(goright2,'Right')

while True:
  wn.update()
  if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
    time.sleep(1)
    head.goto(-100,0)
    head.direction = 'stop'
    for segment in segments:
        segment.goto(1000,1000)
    segments.clear()
    score=0
    delay=0.1

    pen.clear()
    pen.write(f'Score: {score} High Score: {high_score}', align='center', font=('Arial', 20, 'normal'))


  if head2.xcor()>290 or head2.xcor()<-290 or head2.ycor()>290 or head2.ycor()<-290:
    time.sleep(1)
    head2.goto(-100,0)
    head2.direction = 'stop'
    for segment2 in segments2:
        segment2.goto(1000,1000)
    segments2.clear()
    score=0
    delay=0.1

    pen.clear()
    pen.write(f'Score: {score} High Score: {high_score}', align='center', font=('Arial', 20, 'normal'))
  if head.distance(food)<20:
    x=random.randrange(-280,280,20)
    y=random.randrange(-280,280,20)  
    food.goto(x,y)

    new_segment=turtle.Turtle()
    new_segment.speed(0)
    new_segment.shape('square')
    new_segment.color('gray')
    new_segment.pu()
    segments.append(new_segment)
    delay-=0.001
    score+=10
    if score>high_score:
      high_score=score
    pen.clear()
    pen.write(f'Score: {score} High Score: {high_score}', align='center', font=('Arial', 20, 'normal'))

  if head2.distance(food)<20:
    x=random.randrange(-280,280,20)
    y=random.randrange(-280,280,20)  
    food.goto(x,y)

    new_segment=turtle.Turtle()
    new_segment.speed(0)
    new_segment.shape('square')
    new_segment.color('gray')
    new_segment.pu()
    segments2.append(new_segment)
    delay-=0.001
    score+=10
    if score>high_score:
      high_score=score
    pen.clear()
    pen.write(f'Score: {score} High Score: {high_score}', align='center', font=('Arial', 20, 'normal'))
  for index in range(len(segments)-1,0,-1):
    x=segments[index-1].xcor()
    y=segments[index-1].ycor()
    segments[index].goto(x,y)

  for index in range(len(segments2)-1,0,-1):
    x=segments2[index-1].xcor()
    y=segments2[index-1].ycor()
    segments2[index].goto(x,y)

  if len(segments)>0:
    x=head.xcor()
    y=head.ycor()
    segments[0].goto(x,y)

  if len(segments2)>0:
    x=head2.xcor()
    y=head2.ycor()
    segments2[0].goto(x,y)

  move()
  move2()
  for segment in segments:
    if segment.distance(head)<20:
      time.sleep(1)
      head.goto(-100,0)
      head.direction='stop'


      for segment in segments:
        segment.goto(1000,1000)

      segments.clear()
      score=0
      delay=0.1
      pen.clear()
      pen.write(f'Score: {score} High Score: {high_score}', align='center', font=('Arial', 20, 'normal'))


  for segment2 in segments2:
    if segment2.distance(head)<20:
      time.sleep(1)
      head2.goto(-100,0)
      head2.direction='stop'


      for segment2 in segments2:
        segment2.goto(1000,1000)

      segments2.clear()
      score=0
      delay=0.1
      pen.clear()
      pen.write(f'Score: {score} High Score: {high_score}', align='center', font=('Arial', 20, 'normal'))
  time.sleep(delay)
wn.mainloop()
#wn.exitonclick()
