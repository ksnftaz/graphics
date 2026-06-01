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

    # Line
    for i in range(351):
        glVertex2f(50 + i, 50 + i * 250 / 350)

    glEnd()
    glFlush()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Line")
glutDisplayFunc(showScreen)
glutMainLoop()