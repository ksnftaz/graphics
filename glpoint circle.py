from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glOrtho(0, 500, 0, 500, 0, 1)
    glBegin(GL_POINTS)
    glColor3f(1, 0, 0)
    for i in range(1000):
        t = 2 * math.pi * i / 1000
        glVertex2f(250 + 100 * math.cos(t), 250 + 100 * math.sin(t))
    glEnd()
    glFlush()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Circle")
glutDisplayFunc(showScreen)
glutMainLoop()