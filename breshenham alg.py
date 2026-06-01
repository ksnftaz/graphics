from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math


def breshenhamLine(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    p = 2 * dy - dx
    x = x1
    y = y1
    glVertex2f(x, y)
    while x <= x2:
        if p < 0:
            x = x + 1
            p = p + 2 * dy
        else:
            x = x + 1
            y = y + 1
            p = p + 2 * dy - 2 * dx
        glVertex2f(x, y)
def main():
    glBegin(GL_POINTS)
    glColor3f(1, 0, 0)
    breshenhamLine(50, 50, 400, 300)  
    glEnd()
def showScreen():
    glClearColor(1,1,1,1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, 0, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    main()
    glFlush()
glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutInitWindowPosition(300, 300)
glutCreateWindow(b"Bresenham Line")
glutDisplayFunc(showScreen)
glutMainLoop()
