import turtle
tina = turtle.Turtle()
tina.shape("turtle")

tina.speed(0)

# met tracer(10) tekent tina elke 10e frame, ze gaat dus 10x zo snel
# als je tracer(0) gebruikt slaat tina _alle_ animatie over, 
# gebruik dan update() (zie regel 30) om in een keer 
# alles te tekenen
turtle.Screen().tracer(10) 

def tree(d, s):
    if d > 0:
        tina.forward(s)
        tree(d-1, s*.8)
        tina.right(120)
        tree(d-3, s*.5)
        tina.right(120)
        tree(d-3, s*.5)
        tina.right(120)
        tina.backward(s)

tina.pencolor("dark green")
tina.left(90)
tina.backward(50)

tree(15, 50)

#turtle.Screen().update()
