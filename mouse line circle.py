from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

cx, cy, r = 250, 250, 50  # circle center(window r center) and radius
mouse_x, mouse_y = 400, 250  # starting mouse position

def drawLine(x1, y1, x2, y2):
    step = max(abs(x2-x1), abs(y2-y1))
    if step == 0:
        return
    for i in range(int(step)+1):
        t = i / step
        glVertex2f(x1 + t*(x2-x1), y1 + t*(y2-y1))

def drawCircle(center_x, center_y, radius):
    for i in range(1000):
        t = 2 * math.pi * i / 1000
        glVertex2f(center_x + radius*math.cos(t),
                   center_y + radius*math.sin(t))

def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # angle from circle center to mouse
    angle = math.atan2(mouse_y - cy, mouse_x - cx)

    # touch point — where line grazes the circle
    tx = cx + r * math.cos(angle)
    ty = cy + r * math.sin(angle)

    # tangent direction is perpendicular to radius
    # so just rotate angle by 90 degrees
    tangent_dx = -math.sin(angle)  # perpendicular x direction
    tangent_dy =  math.cos(angle)  # perpendicular y direction

    # extend the tangent line 150 units both ways from touch point
    length = 150
    lx1 = tx - tangent_dx * length
    ly1 = ty - tangent_dy * length
    lx2 = tx + tangent_dx * length
    ly2 = ty + tangent_dy * length

    glBegin(GL_POINTS)

    # draw circle in red
    glColor3f(1, 0, 0)
    drawCircle(cx, cy, r)

    # draw tangent line in blue
    glColor3f(0, 0, 1)
    drawLine(lx1, ly1, lx2, ly2)

    # draw touch point in green (big dot)
    glColor3f(0, 0.8, 0)
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            glVertex2f(tx + dx, ty + dy)

    glEnd()
    glFlush()

def mouseMove(x, y):
    global mouse_x, mouse_y
    # convert mouse y because GLUT y is flipped (top=0) vs OpenGL (bottom=0)
    mouse_x = x
    mouse_y = 500 - y
    glutPostRedisplay()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutInitWindowPosition(300, 300)
glutCreateWindow(b"Tangent Line")
glutDisplayFunc(showScreen)
glutPassiveMotionFunc(mouseMove)  # tracks mouse WITHOUT clicking
glutMainLoop()