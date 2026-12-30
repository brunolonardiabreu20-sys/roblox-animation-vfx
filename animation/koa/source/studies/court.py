group('05   /   Twilight court')


def court():
    # The deck is built in world space. Only the rear balustrade and the
    # orientation of the compass use the azimuth of the establishing shot.
    yaw = math.atan2(8, 20)
    grout = mat('Court • blue-black grout', '1D1D38')
    foundation = ink('Court • basalt', '27223C')
    stone = [mat('Court • slate %02d' % i, c) for i, c in enumerate((
        '262840', '292A45', '2D2D4A', '303251', '333555', '38395A', '393B5E'))]
    bronze = mat('Court • weathered bronze', '89523D')
    dull = mat('Court • burnished gold', 'B67847')
    bright = mat('Court • gilded points', 'E7A957')
    line = mat('Court • slate engraving', '545173')
    wood = ink('Court • lacquered cedar', '812839')
    vermilion = ink('Court • cinnabar rail', 'A03938')
    cap = ink('Court • ebon wood', '2B1D36')
    ember = mat('Court • silk lantern', 'FFA34F', 1.25)
    paper = mat('Court • golden paper', 'FFE19C', 1.15)

    cyl('Round foundation', (0, 0, -.635), 8.74, .98, foundation, 144)
    cyl('Lower step', (0, 0, -1.185), 9.04, .21, grout, 144, bevel=.036)
    cyl('Paving bed', (0, 0, -.115), 8.90, .206, grout, 144, bevel=.025)
    ring('Apron • brass lip', 8.921, .063, .051, bronze, -.146, k=144)
    ring('Apron • lower lip', 8.771, .072, .053, dull, -.93, k=144)

    # Independent faces are batched by stone colour. Slender open joints
    # reveal the continuous dark bed just below the finished surface.
    batches = {}

    def face(name, material, z, points):
        verts, faces = batches.setdefault((name, material), ([], []))
        first = len(verts)
        verts.extend((x, y, z) for x, y in points)
        faces.append(tuple(range(first, len(verts))))

    def polar(r, a):
        return (r * cos(a), r * sin(a))

    def slab(label, material, z, ri, ro, a0, a1, steps):
        angles = [a0 + (a1 - a0) * j / steps for j in range(steps + 1)]
        pts = [polar(ro, a) for a in angles]
        pts.extend(polar(ri, a) for a in reversed(angles))
        face(label, material, z, pts)

    cyl('Central stone', (0, 0, -.035), .889, .07, stone[5], 64)
    rng = random.Random(367)
    edges = (.90, 2.02, 3.20, 4.50, 5.85, 7.23, 8.82)
    for row, (inner, outer, n) in enumerate(zip(edges, edges[1:], (8, 14, 20, 26, 32, 38))):
        step = 2 * pi / n
        margin = .013 / ((inner + outer) * .5)
        for j in range(n):
            a = yaw + step * (j + (.52 if row % 2 else .08))
            tone = (5, 5, 4, 3, 2, 1)[row] + rng.choice((-1, 0, 0, 1))
            slab('Indigo paving', stone[tone], 0, inner + .010, outer - .012,
                 a + margin, a + step - margin, 8)

    # A double compass with hammered lozenges and inset spear points.
    # Relief stays below .014 so the character's contact pass covers it.
    for radius, width, material in (
        (1.26, .027, line), (1.37, .018, line), (3.64, .041, bronze),
        (3.75, .020, dull), (4.31, .022, dull), (4.42, .056, bronze),
        (5.92, .037, line), (7.84, .044, bronze), (8.68, .062, dull),
    ):
        ring('Court • circular inlay', radius, width, .004, material, .004, k=144)

    def jewel(label, material, a, r, length, span, z):
        c, s = cos(a), sin(a)
        face(label, material, z, [
            ((r + x) * c - y * s, (r + x) * s + y * c)
            for x, y in ((length, 0), (0, span), (-length, 0), (0, -span))])

    for j in range(16):
        a = yaw + j * pi / 8
        large = j % 2 == 0
        jewel('Compass • lozenge', dull if large else bronze, a, 4.02,
              .245 if large else .155, .30 if large else .18, .008)
        if large:
            jewel('Compass • inset', grout, a, 4.02, .153, .19, .009)
            jewel('Compass • point', bright, a, 4.02, .078, .092, .011)
            jewel('Outer star', bronze, a, 4.94, .44, .111, .007)
            jewel('Inner star', line, a, 2.88, .60, .085, .007)
        slab('Compass • graduated band', dull, .007, 3.992, 4.046,
             a + .088, a + pi / 8 - .088, 7)
        for side in (-1, 1):
            jewel('Compass • sparks', bright, a + pi / 16 + side * .033,
                  4.14, .049, .019, .008)
    for (name, material), (verts, faces) in batches.items():
        mesh(name, verts, faces, material)

    # Shallow rear arc. Keep the upper rail low across the action and
    # reserve the paper lanterns for the outside pair of taller posts.
    def rail_point(t):
        x, y = 8.38 * sin(t), 5.86 * cos(t)
        return (x * cos(yaw) - y * sin(yaw), x * sin(yaw) + y * cos(yaw))

    def lantern(x, y, a):
        cyl('Lantern • foot', (x, y, 1.123), .235, .154, cap, 8, bevel=.012)
        cyl('Lantern • sill', (x, y, 1.219), .334, .068, bronze, 8)
        cyl('Lantern • silk', (x, y, 1.531), .279, .576, ember, 8)
        cyl('Lantern • pane', (x, y, 1.534), .283, .410, paper, 8)
        for i in range(4):
            theta = i * pi / 2
            box('Lantern • stile', (x + .278 * cos(theta), y + .278 * sin(theta), 1.531),
                (.038, .043, .58), cap, angle=theta)
        cyl('Lantern • lintel', (x, y, 1.825), .319, .068, bronze, 8)
        box('Lantern • eaves', (x, y, 1.864), (.735, .735, .073), cap, angle=a, bevel=.026)
        roof = [(u * d, v * d, z) for d, z in ((.345, 1.889), (.093, 2.054))
                for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        mesh('Lantern • hip roof', roof, rimfaces(4), wood, pos=(x, y, 0), rot=(0, 0, a))
        cyl('Lantern • crown', (x, y, 2.091), .079, .102, dull, 8, bevel=.022)

    last = None
    for index in range(-6, 7):
        t = rad(index * 14)
        x, y = rail_point(t)
        a = yaw + math.atan2(-5.86 * sin(t), 8.38 * cos(t))
        if last is not None:
            dx, dy = x - last[0], y - last[1]
            w = sqrt(dx * dx + dy * dy)
            phi = math.atan2(dy, dx)
            for label, z, height, thickness, material in (
                ('Low rail', .206, .131, .118, wood),
                ('Tie rail', .580, .089, .118, wood),
                ('Handrail', .804, .140, .167, vermilion),
                ('Handrail • trim', .875, .027, .155, bronze),
            ):
                box(label, (x - dx / 2, y - dy / 2, z), (w - .095, thickness, height),
                    material, angle=phi, bevel=.009)
            for f in (.25, .5, .75):
                box('Baluster', (x - dx * f, y - dy * f, .403),
                    (.058, .083, .31), wood, angle=phi, bevel=.007)
        last = (x, y)
        for label, z, width, height, material in (
            ('Post • socket', .074, .367, .172, cap),
            ('Post • foot band', .181, .286, .062, bronze),
            ('Post • cedar', .544, .218, .813, vermilion),
            ('Post • gilt band', .932, .265, .069, dull),
            ('Post • cap', 1.005, .321, .109, cap),
        ):
            box(label, (x, y, z), (width, width, height), material, angle=a, bevel=.018)
        if abs(index) == 4:
            lantern(x, y, a)


court()
