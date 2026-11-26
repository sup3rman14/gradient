import pgzrun, random
WIDTH,HEIGHT=400,400
TITLE="GRADIENT"

def draw():
    w,h=380,100
    r=255
    b=0
    g=random.randint(0,255)
    for i in range(25):

        a=Rect((0,0),(w,h))
        a.center=200,200
        screen.draw.rect(a,(r,b,g))
        w=w-10
        h=h+10
        r=r-10
        b=b+10

pgzrun.go()