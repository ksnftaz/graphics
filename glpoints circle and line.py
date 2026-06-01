from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, 0, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glBegin(GL_POINTS)
    glColor3f(1, 0, 0)

    cx, cy, r = 250, 250, 80
    slope = 0.5 # 0 = vertical, 1 = 45 degrees, 2 = steeper
    gap = 10  # ← increase this to move lines further away from circle

    # Circle
    for i in range(1000):
        t = 2 * math.pi * i / 1000
        glVertex2f(cx + r * math.cos(t), cy + r * math.sin(t))

    # Left tilted line
    for i in range(cy - r - 50, cy + r + 50):
        glVertex2f(cx - r - gap + slope * (i - cy), i)

    # Right tilted line
    for i in range(cy - r - 50, cy + r + 50):
        glVertex2f(cx + r + gap + slope * (i - cy), i)

    glEnd()
    glFlush()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Circle with Tilted Lines")
glutDisplayFunc(showScreen)
glutMainLoop()