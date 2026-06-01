from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

cx, cy = 250, 250
r = 60
pw, ph = 20, 80  # pillar width, height
speed = 10

def drawLine(x1, y1, x2, y2):
    steps = max(abs(x2 - x1), abs(y2 - y1))
    if steps == 0:
        glVertex2f(x1, y1)
        return
    for i in range(int(steps) + 1):
        t = i / steps
        glVertex2f(x1 + t * (x2 - x1), y1 + t * (y2 - y1))

def drawCircle(x, y, r):
    for i in range(1000):
        t = 2 * math.pi * i / 1000
        glVertex2f(x + r * math.cos(t), y + r * math.sin(t))

def drawRect(x, y, w, h):
    # bottom
    drawLine(x, y, x + w, y)
    # top
    drawLine(x, y + h, x + w, y + h)
    # left
    drawLine(x, y, x, y + h)
    # right
    drawLine(x + w, y, x + w, y + h)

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

    # Circle (steering wheel)
    drawCircle(cx, cy, r)

    # Left pillar
    drawRect(cx - r - pw, cy - ph // 2, pw, ph)

    # Right pillar
    drawRect(cx + r, cy - ph // 2, pw, ph)

    glEnd()
    glFlush()

def keyPress(key, x, y):
    global cx, cy
    if key == GLUT_KEY_LEFT:
        cx -= speed
    elif key == GLUT_KEY_RIGHT:
        cx += speed
    elif key == GLUT_KEY_UP:
        cy += speed
    elif key == GLUT_KEY_DOWN:
        cy -= speed
    glutPostRedisplay()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Steering Wheel - Arrow Keys to Move")
glutDisplayFunc(showScreen)
glutSpecialFunc(keyPress)
glutMainLoop()