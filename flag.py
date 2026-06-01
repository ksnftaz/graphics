from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math


def draw_shapes():
    # --- BASE (square) ---
    glBegin(GL_QUADS)
    glColor3f(0.4, 0.25, 0.1)
    glVertex2f(220, 50)
    glVertex2f(280, 50)
    glVertex2f(280, 80)
    glVertex2f(220, 80)
    glEnd()

    # --- PILLAR (pole) ---
    glBegin(GL_QUADS)
    glColor3f(0.6, 0.6, 0.6)
    glVertex2f(245, 80)
    glVertex2f(255, 80)
    glVertex2f(255, 400)
    glVertex2f(245, 400)
    glEnd()

    # --- GREEN FLAG BACKGROUND ---
    glBegin(GL_QUADS)
    glColor3f(0.0, 0.4, 0.2)
    glVertex2f(255, 270)
    glVertex2f(450, 270)
    glVertex2f(450, 400)
    glVertex2f(255, 400)
    glEnd()

    # --- RED SQUARE (instead of circle) ---
    cx, cy, r = 352, 335, 40
    glBegin(GL_QUADS)
    glColor3f(1.0, 0.0, 0.0)
    glVertex2f(cx - r, cy - r)  # bottom-left
    glVertex2f(cx + r, cy - r)  # bottom-right
    glVertex2f(cx + r, cy + r)  # top-right
    glVertex2f(cx - r, cy + r)  # top-left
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
    glutCreateWindow(b"Bangladesh Flag")
    glClearColor(1.0, 1.0, 1.0, 1.0)  # AFTER window creation
    glutDisplayFunc(show_screen)
    glutMainLoop()