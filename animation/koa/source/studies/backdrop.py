"""Distant scenery for the fixed Cinderfall shot. All geometry is static."""


def backdrop(box, cyl, mat):
    from math import atan, cos, sin, pi

    # Compose on staggered vertical planes. u runs left to right, v down.
    # A plane's depth is its world Y coordinate on the camera centreline.
    yaw = atan(0.4)
    right, away = cos(yaw), sin(yaw)
    serial = 0

    def point(depth, u, v):
        dx = (u - .5) * .8 * (depth + 20)
        return (-.4 * depth + right * dx, depth + away * dx,
                3 - .145 * depth + (.5 - v) * .45 * (depth + 20))

    def strip(label, depth, x0, x1, top, bottom, ink):
        nonlocal serial
        serial += 1
        size = (.8 * (depth + 20) * (x1 - x0), .038,
                .45 * (depth + 20) * (bottom - top))
        box(f"{label} {serial:03}", point(depth, (x0 + x1) / 2, (top + bottom) / 2),
            size, ink, angle=yaw)

    # Deliberate colour bands, with extra room for a slight camera drift.
    stops = [(-.18, "392448"), (.00, "67375D"), (.17, "AE506B"),
             (.35, "E77671"), (.51, "FA9A69"), (.68, "FFC17B")]
    for i in range(24):
        top = -.22 + i * .04
        v = max(stops[0][0], min(stops[-1][0], top + .02))
        for (a, first), (b, second) in zip(stops, stops[1:]):
            if a <= v <= b:
                amount = (v - a) / (b - a)
                rgb = [round(int(first[j:j+2], 16) * (1 - amount)
                             + int(second[j:j+2], 16) * amount) for j in (0, 2, 4)]
                ink = mat(f"Dusk {i:02}", "".join(f"{c:02X}" for c in rgb))
                strip("Dusk", 45, -1.2, 2.2, top if i else -1.5, top + .04 if i<23 else 2.4, ink)
                break

    sun_axis = (pi / 2 - atan(.145 * right), 0, yaw)
    for name, depth, radius, tint in (
        ("Apricot rim", 40.6, 4.61, "FFB479"),
        ("Setting sun", 40, 4.30, "FFF1BC"),
    ):
        cyl(name, point(depth, .23, .25), radius, .046, mat(name, tint),
            sides=64, rot=sun_axis)

    # Broken ribbons thin out toward the centre where the hammer passes.
    def wisps(label, depth, color, strokes):
        ink = mat(label, color)
        for x0, x1, v, h in strokes:
            strip(label, depth, x0, x1, v, v + h, ink)

    wisps("Plum streamers", 38, "99506D", [
        (-.10, .111, .135, .010), (.049, .133, .130, .005),
        (.635, .857, .114, .008), (.687, .946, .105, .009),
        (.881, 1.13, .094, .011)])
    wisps("Coral streamers", 37, "F39779", [
        (-.13, .107, .296, .012), (.059, .179, .308, .006),
        (.275, .412, .349, .007), (.309, .47, .343, .006),
        (.609, .734, .276, .005), (.704, .828, .264, .012),
        (.755, .796, .259, .005), (.869, 1.16, .246, .006)])

    # Each pair is the next cliff edge and the height of the adjoining shelf.
    def range_layer(label, depth, ink, profile):
        x0 = -1.2
        for x1, top in profile:
            strip(label, depth, x0, x1 if x1<1.165 else 2.2, top, 2.4, ink)
            x0 = x1

    range_layer("Copper peaks", 34, mat("Copper haze", "C16B72"), [
        (-.015, .368), (.025, .394), (.047, .355), (.062, .317),
        (.093, .361), (.119, .412), (.157, .447), (.237, .486),
        (.272, .467), (.316, .433), (.336, .391), (.355, .374),
        (.380, .416), (.418, .462), (.524, .493), (.558, .461),
        (.610, .428), (.635, .382), (.658, .345), (.672, .325),
        (.693, .371), (.727, .426), (.764, .453), (.854, .502),
        (.880, .436), (.905, .379), (.918, .310), (.954, .282),
        (.968, .339), (1.027, .381), (1.17, .350)])
    wisps("Horizon vapour", 31, "E58A78", [
        (-.08, .142, .458, .011), (.042, .203, .469, .006),
        (.265, .411, .492, .009), (.340, .481, .501, .005),
        (.543, .729, .451, .007), (.594, .700, .458, .008),
        (.846, 1.1, .415, .010), (.897, 1.13, .407, .008)])

    plum = mat("Plum rock", "89516B")
    range_layer("Shrine ridge", 27, plum, [
        (-.017, .476), (.049, .511), (.082, .543), (.124, .584),
        (.209, .584), (.229, .611), (.251, .637), (.319, .661),
        (.378, .624), (.408, .612), (.445, .650), (.492, .683),
        (.589, .656), (.637, .613), (.663, .584), (.705, .608),
        (.739, .552), (.762, .538), (.859, .538), (.879, .582),
        (.931, .606), (.954, .569), (.979, .503), (1.17, .469)])

    windows = mat("Lantern panes", "FFBA6D")

    def shrine(depth, u, base, scale, levels, ink):
        def band(label, v, width, height, col, x=0, offset=0):
            x = u + x * scale
            strip(label, depth - offset, x - width * scale / 2, x + width * scale / 2,
                  base - (v + height) * scale, base - v * scale, col)

        band("Plinth", -.006, .088, .014, ink)
        for tier in range(levels):
            h = tier * .067 + .008
            w = .120 - tier * .014
            band("Sanctuary", h, w * .45, .035, ink)
            band("Rafter", h + .035, w * .78, .007, ink)
            band("Roof", h + .042, w, .008, ink)
            band("Roof", h + .050, w * .66, .009, ink)
            band("Roof", h + .059, w * .43, .008, ink)
            for sign in (-1, 1):
                band("Eave", h + .050, .009, .008, ink, sign * (w / 2 - .0045))
                band("Lantern", h + .011, .004, .013, windows, sign * w * .112, .12)
        top = levels * .067 + .008
        band("Spire", top, .004, .049, ink)
        band("Crown", top + .008, .025, .006, ink)
        band("Crown", top + .021, .012, .006, ink)

    shrine(26, .165, .584, .68, 2, plum)
    shrine(25, .807, .538, .96, 3, mat("Eastern shrine", "553654"))
    wisps("Valley mist", 23, "B76C79", [
        (-.12, .084, .557, .009), (.025, .136, .566, .006),
        (.165, .312, .658, .013), (.660, .846, .608, .009),
        (.736, .887, .599, .009), (.917, 1.11, .576, .014)])
    range_layer("Violet ridge", 20, mat("Violet rock", "563758"), [
        (-.047, .542), (.009, .598), (.039, .621), (.104, .662),
        (.140, .689), (.187, .718), (.249, .741), (.272, .775),
        (.344, .801), (.401, .821), (.475, .864), (.592, .838),
        (.613, .802), (.682, .778), (.718, .732), (.751, .714),
        (.802, .670), (.853, .694), (.902, .655), (.940, .630),
        (.963, .587), (.997, .556), (1.052, .528), (1.17, .486)])
    range_layer("Outer crags", 18, mat("Crags in shadow", "382748"), [
        (.014, .685), (.058, .714), (.118, .753), (.145, .799),
        (.205, .861), (.264, .891), (.336, .956), (.664, 1.008),
        (.753, .958), (.779, .907), (.858, .844), (.915, .818),
        (.982, .763), (1.038, .707), (1.17, .649)])
