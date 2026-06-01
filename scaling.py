from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def showScreen():
    glClearColor(1, 1, 1, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, 0, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Draw green (scaled) triangle FIRST
    glPushMatrix()
    glColor3f(0, 1, 0) #green "RGB" ==> R=0, G=1, B=0
    glScalef(1.99, 2, 1)
    glBegin(GL_TRIANGLES)
    glVertex2f(0, 0)
    glVertex2f(200, 0)
    glVertex2f(100, 100)
    glEnd()
    glPopMatrix()

    # Draw red (original) triangle AFTER so it renders on top
    glColor3f(1, 0, 0) #red of RGB ==> R=1, G=0, B=0
    glBegin(GL_TRIANGLES)
    glVertex2f(0, 0)
    glVertex2f(200, 0)
    glVertex2f(100, 100)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500)
glutInitWindowPosition(300, 300)
glutCreateWindow(b"Scale")
glutDisplayFunc(showScreen)
glutMainLoop()