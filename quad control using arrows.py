from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

xx = 0.0
yy = 0.0

def draw_square():
    glBegin(GL_QUADS)
    glColor3f(0.5, 0.5, 0.5)
    glVertex2f(xx - 0.2, yy - 0.2)
    glVertex2f(xx + 0.2, yy - 0.2)
    glVertex2f(xx + 0.2, yy + 0.2)
    glVertex2f(xx - 0.2, yy + 0.2)
    glEnd()

def arrowkey(key, a, b):
    global xx, yy
    if key == GLUT_KEY_DOWN:
        yy -= 0.1
    elif key == GLUT_KEY_UP:
        yy += 0.1
    elif key == GLUT_KEY_LEFT:
        xx -= 0.1
    elif key == GLUT_KEY_RIGHT:
        xx += 0.1
    glutPostRedisplay()

def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    draw_square()
    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutInitWindowPosition(20, 200)
glutCreateWindow(b"Event Handling")
glutDisplayFunc(showScreen)
glutSpecialFunc(arrowkey)
glutMainLoop()