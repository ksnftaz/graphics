from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *


def ddaLine(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    m = dy / dx
    x = x1
    y = y1
    glVertex2f(x, y)
    if abs(m) <= 1:
        while x <= x2:
            x += 1
            y += m
            glVertex2f(x, y)
    else:
        while y <= y2:
            y += 1
            x += 1/m
            glVertex2f(x, y)
def main():
    glBegin(GL_POINTS)
    glColor3f(1, 0, 0)
    ddaLine(50, 50, 400, 300)
    glEnd()
def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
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
glutCreateWindow(b"DDA Line")
glutDisplayFunc(showScreen)
glutMainLoop()
