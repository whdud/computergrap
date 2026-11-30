#include <GL/freeglut.h>
#include <cmath>
#include <cstdlib>
#include <algorithm>

const float PI = 3.14159265f;
const float R = 0.45f;
const float TILT = 25.0f;
const float ACC = 1.8f;
const float MAXS = 8.0f;

int startTime = 0;
int paused = 0;
float fixedT = 0.0f;
float curS = 0.0f;

float elapsed()
{
    if (paused) return fixedT;
    return (glutGet(GLUT_ELAPSED_TIME) - startTime) / 1000.0f;
}

float distanceAt(float t)
{
    return std::min(MAXS, 0.5f * ACC * t * t);
}

void drawSlope()
{
    glColor3f(0.45f, 0.75f, 0.75f);
    glBegin(GL_QUADS);
    glVertex3f(-4.6f, 0.0f, -1.5f);
    glVertex3f(-4.6f, 0.0f, 1.5f);
    glVertex3f(4.6f, 0.0f, 1.5f);
    glVertex3f(4.6f, 0.0f, -1.5f);
    glEnd();
}

void drawBall()
{
    glColor3f(0.0f, 0.55f, 0.6f);
    glutSolidSphere(R, 32, 24);
    glColor3f(0.0f, 0.2f, 0.25f);
    glutWireSphere(R * 1.01f, 12, 10);
}

void display()
{
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    gluLookAt(-2.0, 6.0, 11.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0);

    glRotatef(TILT, 0.0f, 0.0f, 1.0f);
    drawSlope();

    glPushMatrix();
    glTranslatef(4.0f - curS, R, 0.0f);
    glRotatef(curS / R * 180.0f / PI, 0.0f, 0.0f, 1.0f);
    drawBall();
    glPopMatrix();

    glutSwapBuffers();
}

void timer(int v)
{
    curS = distanceAt(elapsed());
    glutPostRedisplay();
    glutTimerFunc(16, timer, 0);
}

void reshape(int w, int h)
{
    glViewport(0, 0, w, h);
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    gluPerspective(45.0, (double)w / h, 0.1, 100.0);
}

void keyboard(unsigned char key, int x, int y)
{
    if (key == 27) exit(0);
    if (key == 'r') {
        paused = 0;
        startTime = glutGet(GLUT_ELAPSED_TIME);
    }
    if (key >= '0' && key <= '3') {
        paused = 1;
        fixedT = key - '0';
    }
}

int main(int argc, char** argv)
{
    glutInit(&argc, argv);
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH);
    glutInitWindowSize(900, 650);
    glutCreateWindow("HW2_3_1");
    glClearColor(1.0f, 1.0f, 1.0f, 1.0f);
    glEnable(GL_DEPTH_TEST);
    startTime = glutGet(GLUT_ELAPSED_TIME);
    glutDisplayFunc(display);
    glutReshapeFunc(reshape);
    glutKeyboardFunc(keyboard);
    glutTimerFunc(16, timer, 0);
    glutMainLoop();
    return 0;
}
