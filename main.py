from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import scoreboard
import time

Screen = Screen()
Screen.setup(width=600, height=600)
Screen.bgcolor("black")
Screen.title("My snake Game")
Screen.tracer(0)

snake = Snake()
food = Food()
scoreboard =scoreboard()

Screen.listen()
Screen.onkey(snake.up, "Up")
Screen.onkey(snake.down, "Down")
Screen.onkey(snake.left, "Left")
Screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
      Screen.update()
      time.sleep(0.1)
      snake.move()

      #detect collision with food.
      if snake.head.distance(food) < 15:
            food.refresh()
            snake.extend()
            scoreboard.increase_score()

      #detect collision with wall.
      if snake.head.xcor() > 300 or snake.head.xcor() < -300 or snake.head.ycor() > 300 or snake.head.ycor() < -300:
           scoreboard.reset()
           snake.reset()

      #detect collision with tail.
      #if head collides with any segment in the tail:
      #trigger game_over
      for segment in snake.segments:
            if segment == snake.head:
                  pass
            elif snake.head.distance(segment) <10 :
                  scoreboard.reset()
                  snake.reset()
               
                

Screen.exitonclick()