import pygame as pg
import random
import math

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
FPS = 30
BACKGROUND = (200,200,200)
POINT_COLOR = "black"
POINT_RADIUS = 5
LINE_COLOR = "black"
TRIANGLE_EDGE_COLOR = "red"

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

triangles = []
polygon = []

def draw_border():
    length = len(polygon)
    for i in range(length):
        a = polygon[i]
        b = polygon[(i - 1) % length]
        pg.draw.line(screen, LINE_COLOR, a, b)

def triangulate():
    global head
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

def printLL():
    i = len(polygon)
    node = head
    print("Head")
    while i > 0:
        i -= 1
        print(node.data)
        node = node.next
    print("tail")
    print()

def generate_ran_point():
    weights = [triangle.area for triangle in triangles]
    triangle = random.choices(triangles, weights)[0]
    r1 = math.sqrt(random.random())
    r2 = random.random()
    global ran_point
    x = (1 - r1) * triangle.a.x + r1 * (1 - r2) * triangle.b.x + r1 * r2 * triangle.c.x
    y = (1 - r1) * triangle.a.y + r1 * (1 - r2) * triangle.b.y + r1 * r2 * triangle.c.y
    ran_point = x, y

border = False
running = True
is_triangulated = False
has_ran_point = False
while running:
    clock.tick(FPS)
    screen.fill(BACKGROUND)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                polygon.append(pg.math.Vector2(pg.mouse.get_pos()))
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                if len(polygon) >= 3:
                    border = True
                    is_triangulated = True
                    triangulate()
            if event.key == pg.K_p:
                generate_ran_point()
                has_ran_point = True
            if event.key == pg.K_r:
                border = False
                polygon = []
                triangles = []
                head = Node()
                has_ran_point = False
    
    for point in polygon:
        pg.draw.circle(screen, POINT_COLOR, point, POINT_RADIUS)
    if border:
        draw_border()
    if is_triangulated:
        for triangle in triangles:
            pg.draw.line(screen, TRIANGLE_EDGE_COLOR, triangle.a, triangle.b)
            pg.draw.line(screen, TRIANGLE_EDGE_COLOR, triangle.b, triangle.c)
            pg.draw.line(screen, TRIANGLE_EDGE_COLOR, triangle.c, triangle.a)
    if has_ran_point:
        pg.draw.circle(screen, "red", ran_point, POINT_RADIUS)

    pg.display.flip()