import pygame as p

p.init()
s = p.display.set_mode((500, 300))
c = p.time.Clock()

x, y = 200, 150
v = 5

r = True
while r:
    for e in p.event.get():
        if e.type == p.QUIT:
            r = False

    k = p.key.get_pressed()

    if k[p.K_a]: x -= v
    if k[p.K_d]: x += v
    if k[p.K_w]: y -= v
    if k[p.K_s]: y += v

    s.fill((0,0,0))
    p.draw = p.draw.rect(s, (255,0,0), (x, y, 30, 30))
    p.display.update()
    c.tick(60)

p.quit()
