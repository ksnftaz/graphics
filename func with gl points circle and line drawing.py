from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

def drawLine(x1, y1, x2, y2):
    steps = max(abs(x2 - x1), abs(y2 - y1))
    for i in range(int(steps) + 1):
        t = i / steps
        glVertex2f(x1 + t * (x2 - x1), y1 + t * (y2 - y1))

def drawCircle(cx, cy, r):
    for i in range(1000):
        t = 2 * math.pi * i / 1000
        glVertex2f(cx + r * math.cos(t), cy + r * math.sin(t))

def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, 0, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    cx, cy, r = 250, 250, 80

    glBegin(GL_POINTS)
    glColor3f(1, 0, 0)

    drawCircle(cx, cy, r)

    # Left pillar touching circle
    drawLine(cx - r, cy - r, cx - r, cy + r)

    # Right pillar touching circle
    drawLine(cx + r, cy - r, cx + r, cy + r)

    glEnd()
    glFlush()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Static - Circle & Lines")
glutDisplayFunc(showScreen)
glutMainLoop()