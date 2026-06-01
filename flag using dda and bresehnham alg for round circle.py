from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *


def fillCircle(cx, cy, r):
    x = 0
    y = r
    p = 1 - r
    while x <= y:
        for i in range(cx - y, cx + y + 1):
            glVertex2f(i, cy + x)
            glVertex2f(i, cy - x)
        for i in range(cx - x, cx + x + 1):
            glVertex2f(i, cy + y)
            glVertex2f(i, cy - y)
        if p < 0:
            x += 1
            p += 4 * x + 6
        else:
            x += 1
            y -= 1
            p += 4 * (x - y) + 10


def draw_shapes():
    #base
    glBegin(GL_QUADS)
    glColor3f(0.4, 0.25, 0.1)
    glVertex2f(220, 50)
    glVertex2f(280, 50)
    glVertex2f(280, 80)
    glVertex2f(220, 80)
    glEnd()


    #Pillar
    glBegin(GL_QUADS)
    glColor3f(0.6, 0.6, 0.6)
    glVertex2f(245, 80)
    glVertex2f(255, 80)
    glVertex2f(255, 400)
    glVertex2f(245, 400)
    glEnd()


    #green flag background
    glBegin(GL_QUADS)
    glColor3f(0.0, 0.4, 0.2)
    glVertex2f(255, 270)
    glVertex2f(450, 270)
    glVertex2f(450, 400)
    glVertex2f(255, 400)
    glEnd()


    #flag circle
    glBegin(GL_POINTS)
    glColor3f(1.0, 0.0, 0.0)
    fillCircle(352, 335, 40)  # center of flag, radius 40
    glEnd()


def show_screen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, 500, 0, 500, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    draw_shapes()
    glutSwapBuffers()


if __name__ == "__main__":
    glutInit()
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(200, 200)
    glutCreateWindow(b"Flag")
    glutDisplayFunc(show_screen)
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glutMainLoop()

