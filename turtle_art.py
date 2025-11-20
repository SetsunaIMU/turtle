import turtle
import random
class Turtle:
    def __init__(self):
        turtle.speed(0)
        turtle.bgcolor('black')
        turtle.tracer(0)
        turtle.colormode(255)

    def draw_polygon(self, num_sides, size, orientation, location, color, border_size):
        turtle.penup()
        turtle.goto(location[0], location[1])
        turtle.setheading(orientation)
        turtle.color(color)
        turtle.pensize(border_size)
        turtle.pendown()
        for _ in range(num_sides):
            turtle.forward(size)
            turtle.left(360/num_sides)
        turtle.penup()

    def get_new_color(self):
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    def create_art(self, range_art, range2=0, check=''):

        if range2 == 0:
            num_sides = range_art
        else:
            num_sides = random.randint(range_art, range2) 
        size = random.randint(50, 150)
        orientation = random.randint(0, 90)
        location = [random.randint(-300, 300), random.randint(-200, 200)]
        color = self.get_new_color()
        border_size = random.randint(1, 10)
        self.draw_polygon(num_sides, size, orientation, location, color, border_size)

        # specify a reduction ratio to draw a smaller polygon inside the one above
        if check != '':
            if check == 'inside':
                num_layers = 2
            elif check == 'random':
                num_layers = random.choice([0, 2])  
            reduction_ratio = 0.618
            for layer in range(num_layers): 
                turtle.penup()
                turtle.forward(size*(1-reduction_ratio)/2)
                turtle.left(90)
                turtle.forward(size*(1-reduction_ratio)/2)
                turtle.right(90)
                location[0] = turtle.pos()[0]
                location[1] = turtle.pos()[1]
                size *= reduction_ratio
                layer_border_size = max(1, border_size - layer)
                self.draw_polygon(num_sides, size, (orientation+layer), location, color, layer_border_size)
        

        
select = int(input('Which art do you want to generate? Enter a number between 1 to 9 inclusive: '))
art = Turtle()
if select == 1:
    for _ in range(30):
        art.create_art(3)
elif select == 2:
    for _ in range(30):
        art.create_art(4)
elif select == 3:
    for _ in range(30):
        art.create_art(5)
elif select == 4:
    for _ in range(30):
        art.create_art(3, 5)
elif select == 5:
    for _ in range(30):
        art.create_art(3, 0, 'inside')
elif select == 6:
    for _ in range(30):
        art.create_art(4, 0, 'inside')
elif select == 7:
    for _ in range(30):
        art.create_art(5, 0, 'inside')
elif select == 8:
    for _ in range(30):
        art.create_art(3, 5, 'inside')
elif select == 9:
    for _ in range(30):
        art.create_art(3, 5, 'random')
turtle.update()
turtle.done()
