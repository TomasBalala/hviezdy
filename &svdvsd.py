import py5

stars = []
speed = 0


class Star:
    def __init__(self):
        self.x = py5.random(-py5.width, py5.width)
        self.y = py5.random(-py5.height, py5.height)
        self.z = py5.random(py5.width)
        self.pz = self.z

    def update(self):
        global speed
        self.z -= speed
        if self.z < 1:
            self.z = py5.width
            self.x = py5.random(-py5.width, py5.width)
            self.y = py5.random(-py5.height, py5.height)
            self.pz = self.z

    def show(self):
        py5.fill(255)
        py5.no_stroke()

        sx = py5.remap(self.x / self.z, -1, 1, -py5.width / 2, py5.width / 2)
        sy = py5.remap(self.y / self.z, -1, 1, -py5.height / 2, py5.height / 2)

        r = py5.remap(self.z, 0, py5.width, 8, 0)
        py5.ellipse(sx, sy, r, r)

        px = py5.remap(self.x / self.pz, -1, 1, -py5.width / 2, py5.width / 2)
        py = py5.remap(self.y / self.pz, -1, 1, -py5.height / 2, py5.height / 2)

        self.pz = self.z

        py5.stroke(255)
        py5.line(px, py, sx, sy)


def setup():
    py5.size(800, 800)
    for _ in range(800):
        stars.append(Star())


def draw():
    global speed
    speed = py5.remap(py5.mouse_x, 0, py5.width, 0, 20)

    py5.background(0)
    py5.translate(py5.width / 2, py5.height / 2)

    for star in stars:
        star.update()
        star.show()


if __name__ == "__main__":
    py5.run_sketch()