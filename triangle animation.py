from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
angle = 0
def main():
    global angle


    glColor3f(1, 0, 0)
    glBegin(GL_TRIANGLES)
    glVertex2f(150, 192)
    glVertex2f(350, 192)
    glVertex2f(250, 365)
    glEnd()


    glPushMatrix()
    glColor3f(0, 1, 0)
    glTranslatef(250, 250, 0)
    glRotatef(angle, 0, 0, 1)
    glTranslatef(-250, -250, 0)
    glBegin(GL_TRIANGLES)
    glVertex2f(150, 192)
    glVertex2f(350, 192)
    glVertex2f(250, 365)
    glEnd()
    glPopMatrix()


#timer function
def timer(value):
    global angle
    angle += 2        
    glutPostRedisplay()
    glutTimerFunc(20, timer, 0)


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
glutCreateWindow(b"animation")
glutDisplayFunc(showScreen)
glutTimerFunc(0, timer, 0)
glutMainLoop()
