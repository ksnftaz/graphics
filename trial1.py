from OpenGL.GL import*
from OpenGL.GLUT import*
from OpenGL.GLU import*
import math


def Line(x1,y1, x2,y2):
    step = max(abs(x2-x1), abs(y2-y1))
    for i in range(int(step)+1):
        t = i/step
        glVertex2f(x1 + t*(x2-x1), y1+t*(y2-y1))



def circle(center_x,center_y,radius):
    for i in range(1000):
        t = 2 * math.pi * i/1000
        glVertex2f(center_x + radius*math.cos(t), 
                   center_y + radius*math.sin(t))



def showScreen():
    glClearColor(1,1,1,1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    
    glViewport(0,0,500,500)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0,500,0,500,-1,1)

    glBegin(GL_POINTS)

    glColor3f(1,0,0)

    Line(200,100, 470,490)
    circle(250, 250, 50) #window r cernter e create hoise as 500/2 = 250

    glEnd()

    glFlush()


glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500,500)
glutInitWindowPosition(300,300)
glutCreateWindow(b"My")
glutDisplayFunc(showScreen)
glutMainLoop()
    