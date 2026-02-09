import pygame as pg
import random

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
FPS = 30
BACKGROUND = (200,200,200)
POINT_COLOR = "black"
POINT_RADIUS = 5
LINE_COLOR = "black"
TRIANGLE_EDGE_COLOR = "red"
N_RANDOM_POINTS = 100

pg.init()
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pg.time.Clock()

class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        self.area = self.get_area()
    
    def get_area(self):
        v1 = self.b - self.a
        v2 = self.c - self.a
        cross_product_value = v1.x * v2.y - v1.y * v2.x
        area = 0.5 * abs(cross_product_value)
        return area

class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        self.prev = None

def draw_border():
    length = len(polygon)
    for i in range(length):
        a = polygon[i]
        b = polygon[(i - 1) % length]
        pg.draw.line(screen, LINE_COLOR, a, b)

def triangulate():
    head = Node(polygon[0])
    current = head

    for point in polygon[1:]:
        new_node = Node(point)
        current.next = new_node
        new_node.prev = current
        current = new_node
    current.next = head
    head.prev = current
    
    vertices_count = len(polygon)
    a = head
    b = head.next
    c = b.next
    while vertices_count >= 3:
        triangles.append(Triangle(a.data, b.data, c.data))
        a.next = c
        c.prev = a
        vertices_count -= 1
        a = c
        b = a.next
        c = b.next

def generate_random_point():
    weights = [triangle.area for triangle in triangles]
    triangle = random.choices(triangles, weights)[0]
    u1 = random.random()
    u2 = random.random()
    if u1 + u2 > 1:
        u1 = 1 - u1
        u2 = 1 - u2
    na = triangle.a - triangle.c
    nb = triangle.b - triangle.c
    return na * u1 + nb * u2 + triangle.c

def draw_polygon():
    draw_border()
    for point in polygon:
        pg.draw.circle(screen, POINT_COLOR, point, POINT_RADIUS)

def draw_triangles():
    for triangle in triangles:
        pg.draw.line(screen, TRIANGLE_EDGE_COLOR, triangle.a, triangle.b)
        pg.draw.line(screen, TRIANGLE_EDGE_COLOR, triangle.b, triangle.c)
        pg.draw.line(screen, TRIANGLE_EDGE_COLOR, triangle.c, triangle.a)

def draw_points():
    for point in points:
        pg.draw.circle(screen, "red", point, POINT_RADIUS)

def handle_events():
    global triangles, polygon, points, has_border, running
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                polygon.append(pg.math.Vector2(pg.mouse.get_pos()))
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                if len(polygon) >= 3:
                    triangulate()
                    has_border = True
            if event.key == pg.K_p:
                for i in range(N_RANDOM_POINTS):
                    points.append(generate_random_point())
            if event.key == pg.K_r:
                has_border = False
                polygon = []
                triangles = []
                points = []
                
triangles = []
polygon = []
points = []
has_border = False
running = True
while running:
    clock.tick(FPS)
    screen.fill(BACKGROUND)
    
    handle_events()

    draw_polygon()
    draw_triangles()
    draw_points()

    pg.display.flip()