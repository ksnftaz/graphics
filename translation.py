from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, 0, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glColor3f(1, 0, 0)
    glBegin(GL_TRIANGLES)
    glVertex2f(0, 0)
    glVertex2f(200, 0)
    glVertex2f(100, 100)
    glEnd()

    glPushMatrix()
    glColor3f(0, 1, 0)
    glTranslatef(20, 30, 0)
    glBegin(GL_TRIANGLES)
    glVertex2f(0, 0)
    glVertex2f(200, 0)
    glVertex2f(100, 100)
    glEnd()
    glPopMatrix()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutInitWindowPosition(300, 300)
glutCreateWindow(b"Translate")
glutDisplayFunc(showScreen)
glutMainLoop()