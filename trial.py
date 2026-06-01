from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

#==================================================================================================================


#circle function
def Circle(cx, cy, r):
        for i in range(1000):
            t = 2* math.pi * i/1000
            glVertex2f(cx + r*math.cos(t), cy + r*math.sin(t))


#========================================================================================================================

#square/quad function   

    # x,y = TOP-LEFT corner of the square(in opengl, the origin is at the bottom-left corner of the window, so y increases as we go up), but in real life it's bottom-left corner, so we need to adjust the y coordinate by adding the size of the square to it

    # size = length of each side
    # example: x=100, y=300, size=200
    #
    # so our 4 corners are:
    # top-left(bottom-left)         = (x,        y)        = (100, 300)
    # top-right(bottom-right)       = (x+size,   y)        = (300, 300)
    # bottom-left(top-left)         = (x,        y-size)   = (100, 100)
    # bottom-right(top-right)       = (x+size,   y-size)   = (300, 100)
    #
    # visual:
    # (100,300)————————(300,300)   ← top
    #    |                   |
    #    |                   |
    # (100,100)————————(300,100)   ← bottom

    #in opengl it's flipped vertically, so we need to adjust the y coordinate by adding the size of the square to it
    # (100,100)————————(300,100)   ← top
    #    |                   |
    #    |                   |
    # (100,300)————————(300,300)   ← bottom




def Square(x, y, size):
    # BOTTOM LINE: move left→right, x increases, y stays fixed at BOTTOM
    for i in range(size):
        glVertex2f(x + i, y)

    # TOP LINE: move left→right, x increases, y stays fixed at TOP (y+size)
    for i in range(size):
        glVertex2f(x + i, y + size)

    # LEFT LINE: move bottom→up, y increases, x stays fixed at LEFT (x)
    for i in range(size):
        glVertex2f(x, y + i)

    # RIGHT LINE: move bottom→up, y increases, x stays fixed at RIGHT (x+size)
    for i in range(size):
        glVertex2f(x + size, y + i)


#====================================================================================================================

#cause width stays the same and height stays the same but not equallly height and width meaning left to right and top to bottom are not the same.
# so we just got to work with 2 loops here instead of 4 loops like the quad...
def Rectangle(x, y, w, h):  
    # x,y = bottom-left corner, w = width, h = height
    for i in range(w):
        glVertex2f(x + i, y)           # bottom
        glVertex2f(x + i, y + h)       # top ....i changes but not h, h is fixed at the top right corner
    for i in range(h):
        glVertex2f(x, y + i)           # left
        glVertex2f(x + w, y + i)       # right ..i changes but not w, w is fixed at the top right corner


#====================================================================================================================


def Line(x1, y1, x2, y2):
      
    #we count the max so that their are no gaps in the line, if we count the min  then there will be gaps in the line because we will be skipping some points
    steps = max(abs(x2-x1), abs(y2-y1))

    for i in range(int(steps)+1):
        t = i / steps
        glVertex2f(x1 + t*(x2-x1), y1 + t*(y2-y1))


#====================================================================================================================



def Triangle(x1, y1, x2, y2, x3, y3):
    # just connect 3 corners using drawLine logic
    Line(x1, y1, x2, y2)  # side 1
    Line(x2, y2, x3, y3)  # side 2
    Line(x3, y3, x1, y1)  # side 3




#==================================================================================================================


# Step 1: what shows on the window...drawing something
def showScreen():
    #bg color define
    glClearColor(1,1,1,1) #----> white bg

    #wipes clean the window
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    #fixed view space #if we don't add viewport the "creation" will stretch to the whole window when increase the window
    glViewport(0,0, 500,500)  #---> leftmost bottom corner = 0,0 and rightmost top corner = 500,500

    #matrix mode for projection
    glMatrixMode(GL_PROJECTION)

    #load identity matrix
    glLoadIdentity()

    #orthographic projection------> because of this we don't have to flip the axis....where +y in real life usually how we work with it goes down and -y goes up....so the calculation stays how we are used to......
    glOrtho(0,500, 0,500, 0,1) #---> left(0), right(500), bottom(0), top(500), near(0), far(1)




#==================================================================================================================


#draw something
    glBegin(GL_POINTS)

    glColor3f(1,0,0) #---> red color for the circle
    Circle(250,250,100) #value of the center(cx & cy) of the circle and radius(r)
    
    Square(10,10, 100)

    Rectangle(150, 10, 200, 100) #value of the bottom-left corner(x & y) and width(w) and height(h
    
    Line(10, 15, 100, 150) #value of the first point(x1 & y1) and second point(x2 & y2)

    Triangle(10, 350, 300, 350, 150, 450) #value of the first point(x1 & y1), second point(x2 & y2) and third point(x3 & y3)

    glEnd()
    



#==================================================================================================================


    #push the window to the screee
    glFlush()

#==================================================================================================================



#window creation
glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500,500)
glutInitWindowPosition(300,300)
glutCreateWindow(b"My window")
glutDisplayFunc(showScreen)
glutMainLoop()





#==================================================================================================================