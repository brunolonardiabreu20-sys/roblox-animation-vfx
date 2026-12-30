"""Aftershock • Motion studies, 24 fps. All movement is a pure function of frame.

All trails are evaluated in the same space as their projectiles. The two ends
of Portal Shot deliberately never share object identities or sample positions.
"""
from math import sin, cos, pi, tau, sqrt, atan2, asin

PEAK = {6: 76, 7: 73, 8: 65, 9: 60, 10: 71}
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
INK, IRON, STEEL = '12182F', '243458', '52648D'
WHITE, CYAN, BLUE = 'F1FFFF', '43E9FF', '3862FF'
AMBER, GOLD = 'FF712A', 'FFD855'
ORCHID, PINK = 'AB62FF', 'FF3482'


def add(a, b):
    return (a[0]+b[0], a[1]+b[1], a[2]+b[2])


def sub(a, b):
    return (a[0]-b[0], a[1]-b[1], a[2]-b[2])


def mul(a, k):
    return (a[0]*k, a[1]*k, a[2]*k)


def shift(p, d, k):
    return add(p, mul(d, k))


def lerp(a, b, t):
    return shift(a, sub(b, a), t)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def unit(a):
    return mul(a, 1/sqrt(dot(a, a)))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def axes(n):
    """Right-handed, with the first tangent close to screen horizontal."""
    u = unit(cross(Y, n) if abs(n[1]) < .94 else cross(Z, n))
    return u, cross(n, u)


def euler(u, v, n):
    return atan2(v[2], n[2]), asin(max(-1, min(1, -u[2]))), atan2(u[1], u[0])


def polar(p, u, v, r, a):
    return shift(shift(p, u, r*cos(a)), v, r*sin(a))


def clamp(t):
    return max(0., min(1., t))


def smooth(t):
    t = clamp(t)
    return t*t*(3-2*t)


def orb(s, k, p, diameter, color, glow=1, lite=True):
    if diameter > .009:
        s.obj(k, 'ball', p, (diameter,)*3, color, glow=glow, lite=lite)


def flare(s, k, p, r, color, angle=0):
    if r < .02:
        return
    orb(s, k+'Core', p, r*.48, WHITE, 4)
    for j, a in enumerate([angle, angle+pi/2, angle+pi/4, angle-pi/4]):
        h = (1., .78, .41, .35)[j]*r
        s.obj(k+'Ray'+str(j), 'gem', p, (h*.10, h*.10, h*2),
              color if j in (0, 3) else WHITE, (0, a, 0), glow=3, lite=j < 2)


def sparks(s, k, p, age, duration, radius, color, count=12):
    # Deterministic, slightly asymmetric spray. Darts follow the local velocity.
    if age < 0 or age >= duration:
        return
    t = age/duration
    for j in range(count):
        a = tau*j/count + .23*sin(j*7)
        d = unit((cos(a), .61*sin(5.41*j), sin(a)))
        vel = mul(d, radius*(.66+.34*sin(13.55*j+1)))
        q = shift(shift(p, vel, t*(2-t)), Z, -radius*.33*t*t)
        if q[2] < .05:
            continue
        tail = shift(q, shift(mul(vel, 2-2*t), Z, -radius*.66*t), -.12*(1-t))
        if tail[2] < .025:
            tail = lerp(tail, q, (.025-tail[2])/(q[2]-tail[2]))
        s.line(k+str(j), tail, q, .035*(1-t)+.009, color if j%3 else WHITE,
               glow=2, lite=j%2 == 0)


# 06 • Chain Storm -----------------------------------------------------------
def drone_pos(j, f):
    a = f*.071+j*1.61
    return (-5.52+j*2.84+.36*sin(.78*a),
            .28+(-1)**j*.68+.64*sin(a*.97),
            (2.24 if j%2 == 0 else 4.69)+.51*cos(a*1.27))


def drone(s, k, j, f, hit):
    p = drone_pos(j, f)
    age = f-hit
    recoil = sin(age*.58)*max(0, 1-age/18)**2 if 0 <= age < 18 else 0
    pulse = .5+.5*sin(.13*f+j*1.3)
    s.obj(k+'Hull', 'rock', p, (1.42, 1.11, 1.63), IRON, (.2, .24*recoil, .18*sin(.08*f)))
    s.obj(k+'Mask', 'gem', add(p, (0, -.36, .04)), (1.28, .76, 1.64), INK)
    s.obj(k+'Brow', 'gem', add(p, (0, -.60, .3)), (.41, .29, .89), STEEL)
    s.obj(k+'Eye', 'gem', add(p, (0, -.73, .03)), (.42, .17, .38), 'FE487F', glow=2)
    orb(s, k+'Pupil', add(p, (0, -.81, .03)), .11, 'FFEBDD', 3, False)
    for side in (-1, 1):
        q = k+('L' if side < 0 else 'R')
        a = .33+.11*pulse+.33*recoil
        s.obj(q+'Cheek', 'gem', add(p, (.37*side, -.40, -.22)),
              (.36, .34, .86), STEEL, (0, side*.34, 0))
        s.obj(q+'Wing', 'gem', add(p, ((.72+recoil*.14)*side, .04, .22)),
              (.5, .65, 1.56), IRON, (0, side*a, 0))
        s.obj(q+'Edge', 'gem', add(p, ((.87+recoil*.14)*side, -.195, .35)),
              (.10, .13, 1.22), ORCHID, (0, side*a, 0), glow=1)
        s.obj(q+'Horn', 'cone', add(p, (.53*side, -.08, .79)),
              (.31, .31, .91), STEEL, (0, side*.56, 0))
        s.obj(q+'Slit', 'gem', add(p, (.31*side, -.644, .106)),
              (.45, .097, .107), PINK, (0, -side*.29, 0), glow=2)
    s.obj(k+'Jet', 'gem', add(p, (0, 0, -.84)), (.38, .38, .56+.41*pulse), ORCHID, glow=2)
    for l in range(3):
        h = (l/3+f*.039)%1
        orb(s, k+'Mist'+str(l), add(p, (.13*sin(f*.18+l*2), .08, -1-h*.79)),
            .113*(1-h), BLUE, 1, False)
    s.ring(k+'Echo', (p[0], p[1], .038), .49+pulse*.09, .025,
           '7652C8', n=12, glow=1, lite=False)
    if 0 <= age < 12:
        u = age/12
        q = add(p, (0, -.78, .055))
        orb(s, k+'Hit', p, 1.91*max(0, 1-u*1.7)**.5, CYAN, 3)
        flare(s, k+'Flash', q, 1.98*(1-u)**2, CYAN, .24-.23*u)
        sparks(s, k+'S', q, age, 12, 2.01, CYAN, 14)
        s.ring(k+'Iris', q, .48+1.29*(1-(1-u)**2), .078*(1-u)+.009,
               CYAN, normal=(0, -1, 0), n=14, start=.3+j, sweep=4.97)


def chain(s, f):
    source = (-7.4, .42, 6.81)
    flare(s, 'Source', source, smooth(f/10)*smooth((36-f)/18)*1.2, CYAN, .49)
    for j in range(5):
        k = 'W'+str(j)+'_'
        hit = 24+j*17
        drone(s, k, j, f, hit)
        age = f-hit
        if age <= -12 or f >= 108+j*2:
            continue
        a = drone_pos(j-1, f) if j else source
        b = drone_pos(j, f)
        # One continuous advancing head, with a residual hairline between foes.
        t = clamp((age+12)/12)
        fade = smooth((108+j*2-f)/15)
        power = (.21+.79*smooth((14-age)/14))*fade
        tangent = unit(sub(b, a))
        u, v = axes(tangent)
        pts = [a]
        for l in range(1, 11):
            r = l/10
            sign = (-1)**l
            wobble = (.17+.14*sin(4.47*l+f*.47+j))*(.52+power*.61)
            q = shift(shift(lerp(a, b, r), u, sign*wobble), v, .2*cos(l*2+f*.4))
            pts.append(q if l < 10 else b)
        for l in range(10):
            progress = clamp(t*10-l)
            if progress <= .0001:
                break
            q = k+'Bolt'+str(l)+'_'
            end = lerp(pts[l], pts[l+1], progress)
            s.line(q+'L', pts[l], end, .102*power+.006, 'B0FAFF', glow=4)
            if power > .29:
                s.line(q+'R', add(pts[l], (.06, .05, -.039)),
                       add(end, (.06, .05, -.039)), .052*power, BLUE, glow=3, lite=False)
            if l in (2, 5, 8) and power > .28:
                side = (-1)**l
                m = shift(shift(pts[l], u, side*.58*progress), tangent, .24*progress)
                tip = shift(shift(m, u, side*.18*progress), tangent, .47*progress)
                s.line(q+'A', pts[l], m, .054*power, CYAN, glow=2)
                s.line(q+'B', m, tip, .033*power, CYAN, glow=2)
            if 0 < progress <= 1 and (l+1)/10 >= t and t < 1:
                flare(s, k+'Head', end, .38, CYAN, .5)


# 07 • Gravity Sling ---------------------------------------------------------
WELL = (-2.18, .37, 3.30)
SLING_TARGET = (5.92, .37, 3.30)
UP = (0, .6, .8)


def sling_pos(j, f):
    r = 2.61+.23*sin(j*5.32)
    initial = (-6.81+1.38*j, 2.29*sin(j*8.23)-.62, .43)
    phase = f-(56+j*5)
    # The tangent from a circle to a point at distance d hits at cos(a)=r/d.
    # Match the orbital speed at release, then accelerate to a 16-frame hit.
    d = SLING_TARGET[0]-WELL[0]
    omega = tau/45
    angle = asin(r/d)-pi/2+omega*min(phase, 0)
    p = polar(WELL, X, UP, r, angle)
    if phase > 0:
        t = clamp(phase/16)
        k = 16*omega*r/sqrt(d*d-r*r)
        return lerp(p, SLING_TARGET, t*(k+(1-k)*t))
    return lerp(initial, p, smooth((f-6-j*1.4)/28))


def gravity(s, f):
    force = smooth(f/29)*smooth((115-f)/26)
    r = .24+force*.82
    orb(s, 'Singularity', WELL, 1.93*r, '060714', 0)
    for j, color in enumerate((GOLD, AMBER, ORCHID)):
        s.ring('Horizon'+str(j)+'_', WELL, r*(1.02+.13*j), (.082-.018*j)*r,
               color, glow=3, normal=(0, -.94, .341174), n=28, start=-.105*f+j*2,
               sweep=tau-j*.82, lite=j < 2)
    for j in range(4):
        s.ring('Disk'+str(j)+'_', WELL, r*(1.45+.15*j), .046,
               (AMBER, 'FFEAA4', AMBER, ORCHID)[j], glow=2,
               normal=(.32, -.19, .928), n=14, start=.144*f+j*1.62, sweep=2.41, lite=j%2 == 0)
    for j in range(18):
        t = (f*.023+j*.371)%1
        a = f*.13+j*3.43
        p = polar(WELL, X, UP, (2.45-1.4*t)*r, a)
        orb(s, 'Dust'+str(j), p, r*.123*sin(pi*t), GOLD if j%3 else ORCHID, 2, False)

    # A stationary receiver with a hollow centre makes the point of impact legible.
    p = SLING_TARGET
    s.obj('Keystone', 'gem', p, (1.52, 1.38, 2.48), IRON, (0, 0, .027*f))
    s.obj('Seal', 'gem', add(p, (-.28, -.43, 0)), (.73, .66, 1.52), ORCHID, glow=2)
    s.obj('Inlay', 'gem', add(p, (-.42, -.62, 0)), (.29, .26, .87), 'F7D3FF', glow=2)
    for j in range(3):
        s.ring('SealRing'+str(j)+'_', p, 1.49, .073, ORCHID, glow=2,
               normal=(-.79, -.61, .05), start=tau*j/3+.062*f, sweep=1.62, n=9)
    for j in range(9):
        k = 'Moon'+str(j)+'_'
        age = f-72-j*5
        q = sling_pos(j, f)
        size = .61+.14*cos(j*5)
        if age < 0:
            rot = (j+.073*f, .105*f+j, -.06*f)
            s.obj(k+'Stone', 'rock', q, (size, size*1.09, size*1.29),
                  ('475077', '856459', '524255')[j%3], rot)
            if force > .015:
                s.obj(k+'Rift', 'gem', q, (size*1.34, size*1.24, size*.184*force),
                      GOLD if j%3 else ORCHID, rot, glow=2)
                for l in range(2):
                    a = f*.12+l*pi+j
                    w = add(q, (.69*size*cos(a), -.27*size, .71*size*sin(a)*force))
                    s.obj(k+'Chip'+str(l), 'rock', w, (.16*force, .17*force, .21*force),
                          IRON, rot, lite=False)
        if f < 12+j or age > 9:
            continue
        for l in range(8):
            b = f-l*1.08
            if b > 72+j*5+1:
                continue
            a = sling_pos(j, b-1.08)
            c = sling_pos(j, b)
            if dot(sub(c, a), sub(c, a)) < .0001:
                continue
            s.line(k+'Tail'+str(l), a, c, (.145-.017*l)*smooth((f-10-j)/14),
                   (AMBER if j%3 else ORCHID) if l > 1 else GOLD, glow=2, lite=l < 5)
        if age >= 0:
            flare(s, k+'Flash', add(p, (-.39, -.67, 0)), 1.59*(1-age/10)**2, GOLD, .35+j*.38)
            sparks(s, k+'Hit', p, age, 10, 2.21, AMBER, 10)


# 08 • Portal Shot -----------------------------------------------------------
MOUTH = (4.16, 1.41, 3.01)
EXIT = (-3.48, -.19, 6.64)
WALL_NORMAL = (-.8, -.6, 0.)
CEILING_NORMAL = (0., 0., -1.)


def gate(s, k, p, n, color, accent, f, vertical):
    u = (.6, -.8, 0.) if vertical else X
    v = cross(n, u)
    rot = euler(u, v, n)
    # Flush machined panels, outlined aperture and luminous axial throat.
    base = shift(p, n, -.22)
    s.obj(k+'Plate', 'box', base, (5.10, 5.10, .36), IRON, rot)
    for j in range(4):
        a = j*pi/2
        q = polar(base, u, v, 2.51, a)
        d = add(mul(u, -sin(a)), mul(v, cos(a)))
        s.line(k+'Rail'+str(j), shift(q, d, -2.54), shift(q, d, 2.54),
               .30, STEEL, glow=0, kind='box')
        z = shift(q, n, .195)
        s.line(k+'Trace'+str(j), shift(z, d, -1.55), shift(z, d, 1.55),
               .047, color, glow=2)
        c = polar(p, u, v, 2.94, a+pi/4)
        s.obj(k+'Lock'+str(j), 'gem', c, (.40, .40, .34), color, rot, glow=2)
    s.line(k+'Rim', shift(p, n, -.10), shift(p, n, .10), 4.41, INK, glow=0)
    s.line(k+'Inset', shift(p, n, .105), shift(p, n, .12), 3.83,
           '0B2343' if vertical else '391535', glow=0)
    if not vertical:
        # High and side review cameras see an illuminated reverse face, too.
        back = shift(p, n, -.44)
        s.line(k+'Reverse', shift(p, n, -.38), back, 4.05, INK, glow=0)
        s.ring(k+'ReverseHalo', back, 1.86, .10, color, glow=2, n=20)
        for j in range(4):
            a = j*pi/2
            q = polar(base, u, v, 2.68, a)
            d = add(mul(u, -sin(a)), mul(v, cos(a)))
            s.line(k+'Band'+str(j), shift(q, d, -2.33), shift(q, d, 2.33),
                   .064, color, glow=2)
            orb(s, k+'Stud'+str(j), polar(back, u, v, 2.75, a+pi/4), .29, accent, 2)
    s.ring(k+'Outer', shift(p, n, .14), 1.88, .128, color, glow=3, normal=n, n=32)
    s.ring(k+'Inner', shift(p, n, .16), 1.72, .048, WHITE, glow=2, normal=n, n=32)
    spin = (.075 if vertical else -.075)*f
    for j in range(3):
        a = j*tau/3+spin
        s.ring(k+'Segment'+str(j), shift(p, n, .19), 2.10, .070,
               accent, glow=2, normal=n, start=a, sweep=1.38, n=8)
        s.ring(k+'Vortex'+str(j), shift(p, n, .165), 1.48-j*.28, .037,
               color, glow=1, normal=n, start=-a*2, sweep=2.83, n=9, lite=False)
    for j in range(12):
        t = (f*.024+j*.618)%1
        q = polar(shift(p, n, .18+t*.7), u, v, 1.66+t*.38, j*2.07-spin)
        orb(s, k+'Dust'+str(j), q, .118*sin(t*pi), accent, 2, False)
    kick = smooth((f-52)/8)*smooth((75-f)/15)
    if kick > 0:
        s.ring(k+'Pulse', shift(p, n, .16+(f-52)*.045), 1.91+.42*kick,
               .116*kick, WHITE, normal=n, glow=3, n=24)
        sparks(s, k+'Flare', shift(p, n, .33), f-60, 13, 1.95, color, 12)


def incoming(f):
    t = clamp((f-12)/48)
    # Cubic with its final handle on the wall normal, so the comet enters squarely.
    a = (-7.35, -.25, 1.54)
    b = (-4.0, -3.55, 4.13)
    c = shift(MOUTH, WALL_NORMAL, 5.73)
    return lerp(lerp(lerp(a, b, t), lerp(b, c, t), t),
                lerp(lerp(b, c, t), lerp(c, MOUTH, t), t), t)


def outgoing(f):
    t = clamp((f-60)/18)
    return shift(EXIT, CEILING_NORMAL, 6.35*(.99*t+.01*t*t))


def comet(s, k, f, path, begin, end, u, v, color):
    if f < begin or f >= end+16:
        return
    h = smooth((f-2)/10)
    if f < end:
        p = path(f)
        orb(s, k+'Body', p, .93*h, 'FF932A', 3)
        orb(s, k+'Nucleus', add(p, (0, -.144, .067)), .81*h, 'FFFFD4', 5)
        flare(s, k+'Star', add(p, (0, -.37, .096)), .71*h, WHITE, f*.064)
    for l in range(16):
        a = min(end, f-l)
        b = max(begin, f-l-1)
        if a <= b:
            continue
        r = (16-l)/16
        qa, qb = path(a), path(b)
        s.line(k+'Trail'+str(l), qa, qb, .69*r**1.45, GOLD if l < 6 else AMBER, glow=3)
        for j in range(3):
            phase = j*tau/3+f*.24
            pa = polar(qa, u, v, .45*r, phase+l*.51)
            pb = polar(qb, u, v, .45*(r-1/16), phase+(l+1)*.51)
            s.line(k+'Wisp'+str(j)+'_'+str(l), pa, pb, .11*r+.012,
                   color if j else WHITE, glow=3, lite=j == 0)


def portal(s, f):
    gate(s, 'Wall', MOUTH, WALL_NORMAL, CYAN, BLUE, f, True)
    gate(s, 'Ceiling', EXIT, CEILING_NORMAL, PINK, ORCHID, f, False)
    if f < 12:
        flare(s, 'Ignition', incoming(12), 1.32*smooth(f/10), AMBER, .45)
    comet(s, 'Entry', f, incoming, 12, 60, (.6, -.8, 0), Z, CYAN)
    comet(s, 'Drop', f, outgoing, 60, 78, X, Y, PINK)
    if 60 <= f <= 64:
        flare(s, 'Crossing', shift(MOUTH, WALL_NORMAL, .24), 1.33*(65-f)/5, WHITE)
    age = f-78
    p = outgoing(78)
    if 0 <= age < 32:
        t = age/32
        flare(s, 'Land', p, 2.83*(1-t)**4, GOLD)
        sparks(s, 'Cinders', p, age, 29, 3.75, GOLD, 29)
        for j in range(2):
            u = clamp((age-j*4)/27)
            if 0 < u < 1:
                s.ring('Blast'+str(j), shift(p, Z, -.15+j*.07), .35+3.51*(2*u-u*u),
                       .156*(1-u), (AMBER, GOLD)[j], glow=3, n=24, lite=j == 0)
        for j in range(16):
            a = j*tau/16
            r = .25+2.62*(2*t-t*t)
            h = (1.46+.65*sin(9.3*j))*sin(pi*t)**.71*(1-t)
            q = polar(p, X, Y, r, a)
            s.obj('Plume'+str(j), 'gem', shift(q, Z, h*.61),
                  (.41*(1-t), .18*(1-t), max(.05, 1.96*h)), GOLD if j%2 else AMBER,
                  (0, .66, a), glow=2, lite=j%2 == 0)


# 09 • Spell Thief -----------------------------------------------------------
SPELLS = ('FF5422', '39FFAD', 'BC66FF')
SOCKETS = ((3.4, 0, 5.15), (2.89, 0, 3.27), (3.4, 0, 1.42))
CASTERS = ((-6.11, .20, 5.38), (-6.69, .20, 3.31), (-6.11, .20, 1.24))


def spell_pos(j, f):
    # Catch at 30/45/60. Fire back at 72/86/100, in reverse order.
    source, dest = CASTERS[j], SOCKETS[j]
    t = clamp((f-12-15*j)/18)
    v = clamp((f-72-14*(2-j))/18)
    u = t-v
    q = lerp(source, dest, u)
    bend = .58 if v == 0 else (-.27 if j == 2 else -.57)
    return add(q, (0, -.71*sin(pi*u), bend*sin(pi*u)))


def sigil(s, k, j, p, f, size):
    if size < .021:
        return
    col = SPELLS[j]
    if j == 0:
        # Sun with seven curled plasma tongues.
        orb(s, k+'Sun', p, 1.02*size, col, 2)
        orb(s, k+'Heart', add(p, (0, -.209*size, .03*size)), .80*size, GOLD, 3)
        for l in range(7):
            a = f*.115+l*tau/7
            q = polar(p, X, Z, .54*size, a)
            r = polar(p, X, Z, .78*size, a+.28)
            s.line(k+'Fire'+str(l), q, r, .235*size, col, glow=2, kind='cone')
            s.line(k+'Root'+str(l), p, q, .19*size, col, glow=2, lite=False)
    elif j == 1:
        # Four bladed jade pinwheel with a hollow star centre.
        s.ring(k+'Hub', p, .24*size, .092*size, WHITE, normal=Y, glow=2, n=10)
        for l in range(4):
            a = -f*.108+l*pi/2
            q = polar(p, X, Z, .37*size, a)
            r = polar(p, X, Z, .88*size, a+.34)
            s.line(k+'Blade'+str(l), q, r, .36*size, col, glow=2, kind='cone')
            s.line(k+'Bearing'+str(l), polar(p, X, Z, .22*size, a-.24),
                   q, .214*size, col, glow=2)
            s.line(k+'Glint'+str(l), add(q, (0, -.13*size, 0)), r, .052*size,
                   'ECFFD8', glow=3, lite=False)
    else:
        # Amethyst kite wrapped in a cut-diamond cage.
        s.obj(k+'Shard', 'gem', p, (.89*size, .67*size, 1.34*size), col, (0, 0, .11*f), glow=2)
        s.obj(k+'Cut', 'gem', shift(p, Y, -.27*size),
              (.27*size, .25*size, .81*size), 'FFDEFF', glow=2)
        for l in range(4):
            a = l*pi/2
            q = add(p, (.66*cos(a)*size, 0, .88*sin(a)*size))
            r = add(p, (.66*cos(a+pi/2)*size, 0, .88*sin(a+pi/2)*size))
            s.line(k+'Cage'+str(l), q, r, .065*size, col, glow=2)
            orb(s, k+'Gem'+str(l), q, .14*size, WHITE, 2, False)


def thief(s, f):
    # A heraldic guard behind the three seats. Each seat keeps its own colour.
    outline = [(2.16, 4.99), (5.0, 7.01), (7.61, 5.06), (7.39, 2.53),
               (6.60, 1.37), (5., .14), (3.32, 1.37), (2.54, 2.53)]
    for j in range(8):
        x, z = outline[j]
        y, w = outline[(j+1)%8]
        a, b = (x, .79, z), (y, .79, w)
        s.line('Guard'+str(j), a, b, .29, IRON, glow=0, kind='box')
        s.line('Fillet'+str(j), shift(a, Y, -.149), shift(b, Y, -.149),
               .068, GOLD, glow=2)
        s.obj('Stud'+str(j), 'gem', a, (.42, .52, .44), 'E5A24D')
    center = (5.24, .32, 3.41)
    for j in range(3):
        a = (j-1)*.53
        q = add(center, (1.05+.34*cos(a), .08, (1-j)*1.04))
        s.obj('Plate'+str(j), 'gem', q, (1.45, .76, 1.97), STEEL,
              (0, a, .04))
        s.obj('PlateLine'+str(j), 'gem', shift(q, Y, -.31), (.22, .21, 1.31),
              GOLD, (0, a, .04), glow=1)
        for l in (-1, 1):
            w = (4.97+l*.71, .38, 3.55+(1-j)*2.38)
            s.obj('Scale'+str(j)+str(l), 'gem', w, (1.48, .58, 1.40),
                  STEEL, (0, .32*l, 0), lite=False)
    for j in range(2):
        s.ring('Filigree'+str(j), shift(center, Y, .16), 2.02+.11*j,
               .047-.023*j, GOLD, glow=1, normal=Y, start=.103*f+j*pi,
               sweep=2.50, n=13, lite=False)
    s.obj('Heart', 'gem', center, (3.41, 1.33, 5.00), IRON, (0, 0, .32))
    s.obj('Bezel', 'gem', shift(center, Y, -.51), (1.57, .68, 2.93), 'CF8940')
    s.obj('Core', 'gem', shift(center, Y, -.72), (.88, .64, 2.02), GOLD, glow=2)
    s.obj('CoreLight', 'gem', shift(center, Y, -.93), (.31, .39, 1.34), WHITE, glow=2)
    for j in range(3):
        k = 'Rune'+str(j)+'_'
        begin, end, release = 12+j*15, 30+j*15, 100-j*14
        source, seat = CASTERS[j], SOCKETS[j]
        color = SPELLS[j]
        for l, anchor in enumerate((source, seat)):
            q = k+('Source' if not l else 'Seat')
            base = shift(anchor, Y, .24)
            s.line(q+'Disk', base, shift(base, Y, .37), 1.55, INK, glow=0)
            s.ring(q+'Edge', base, .86, .058, GOLD if l else color, glow=2, normal=Y, n=16)
            for r in range(3):
                a = tau*r/3+(.054 if l else -.047)*f
                w = polar(base, X, Z, .83, a)
                s.obj(q+'Tooth'+str(r), 'gem', w, (.21, .28, .34),
                      color, (0, -a, 0), glow=1, lite=l == 1)
        charge = smooth((f-end+1)/6)*smooth((release+2-f)/5)
        if charge > 0:
            s.line(k+'Stored', shift(seat, Y, .17), center, .098*charge, color, glow=2)
            for l in range(3):
                q = lerp(shift(seat, Y, .18), shift(center, Y, -.64), (f*.046+l/3)%1)
                orb(s, k+'Charge'+str(l), q, .14*charge, WHITE, 2, False)
        p = spell_pos(j, f)
        strength = smooth((f-begin+11)/10)*smooth((release+22-f)/5)
        sigil(s, k, j, p, f, strength*(.91+.06*sin(.22*f+j)))
        for l in range(9):
            a, b = spell_pos(j, f-l-.98), spell_pos(j, f-l)
            if dot(sub(a, b), sub(a, b)) < .0001:
                continue
            r = (9-l)/9
            s.line(k+'Line'+str(l), a, b, .36*r, color, glow=2)
            for side in (-1, 1):
                z = .37*side
                s.line(k+'Trace'+str(l)+str(side), shift(a, Z, z*(r-.11)),
                       shift(b, Z, z*r), .061*r, color, glow=2, lite=False)
        for l, (when, q) in enumerate(((end, seat), (release, seat), (release+18, source))):
            age = f-when
            if 0 <= age < 10:
                flare(s, k+'Flash', q, 1.12*(1-age/10)**2, color, j+.11*age)
                sparks(s, k+'Dust', q, age, 10, 1.53, color, 11)
                s.ring(k+'Wave', q, .82+.064*age, .079*(1-age/10), color, glow=2, n=12, normal=Y)


# 10 • Mirror Maze -----------------------------------------------------------
def laser_path(f):
    pts = [(-7.13, -.19, 3.31)]
    for j in range(4):
        b = 1 if j % 2 == 0 else -1
        a = .062*f+j*1.94
        pts.append((-4.31+2.84*j+.48*sin(a), 1.16*b+.76*cos(1.4*a),
                    3.47+b*(2.11+.41*sin(1.17*a))))
    pts.append((6.91, .22, 3.19))
    return pts


def mirror_basis(before, p, after, spin):
    # Bisect source and destination directions to obey specular reflection at
    # every animated position. In-plane roll is independent of the beam angles.
    n = unit(add(unit(sub(before, p)), unit(sub(after, p))))
    u = unit(sub(X, mul(n, n[0])))
    v = cross(n, u)
    return add(mul(u, cos(spin)), mul(v, sin(spin))), add(mul(v, cos(spin)), mul(u, -sin(spin))), n


def mirror(s, k, before, p, after, j, f):
    u, v, n = mirror_basis(before, p, after, .039*f+j*1.18)
    rot = euler(u, v, n)
    s.obj(k+'Back', 'box', shift(p, n, -.136), (1.95, 1.51, .211), IRON, rot)
    # Front face is exactly at p. Beam origins end on this plane.
    s.obj(k+'Glass', 'box', shift(p, n, -.023), (1.82, 1.36, .046), '649DCC', rot)
    corners = [shift(shift(p, u, x), v, y)
               for x, y in [(1, .775), (-1, .775), (-1, -.775), (1, -.775)]]
    for l, a in enumerate(corners):
        b = corners[(l+1)%4]
        s.line(k+'Silver'+str(l), shift(a, n, -.072), shift(b, n, -.072),
               .132, STEEL, glow=0, kind='box')
        s.line(k+'Edge'+str(l), a, b, .069, CYAN, glow=2)
        s.obj(k+'Clasp'+str(l), 'gem', a, (.27, .26, .41), GOLD, rot, glow=1)
        for sign in (-1, 1):
            q = lerp(a, b, .5+sign*.18)
            s.line(k+'Tick'+str(l)+str(sign), q, lerp(q, p, .21), .043,
                   'E4FCFF', glow=2, lite=False)
    for l in range(2):
        a, b = (corners[0], corners[1]) if l == 0 else (corners[2], corners[3])
        start, end = lerp(a, b, .11), lerp(a, corners[(2*l-1)%4], .50)
        s.line(k+'Glint'+str(l), lerp(start, p, .14), lerp(end, p, .14),
               .039, 'ADE2FF', glow=1, lite=False)
    # Damped jets and levitation sparks on the rear plate.
    s.line(k+'Axle', shift(p, n, -.22), shift(p, n, -.51), .74, INK, glow=0)
    s.line(k+'Jet', shift(p, n, -.51), shift(p, n, -.58), .54, CYAN, glow=2)
    for l in range(4):
        h = (f*.041+l/4)%1
        q = polar(shift(p, n, -.61-h*.47), u, v, .21, l*pi/2)
        orb(s, k+'Ion'+str(l), q, .079*(1-h), CYAN, 2, False)


def maze(s, f):
    pts = laser_path(f)
    for l in range(1, 5):
        mirror(s, 'M'+str(l)+'_', pts[l-1], pts[l], pts[l+1], l, f)
    for end in (False, True):
        k = 'Emitter' if not end else 'Goal'
        p = pts[-1] if end else pts[0]
        n = unit(sub(pts[-2] if end else pts[1], p))
        u, v = axes(n)
        col = GOLD if end else PINK
        s.line(k+'Casing', shift(p, n, -.71), shift(p, n, -.12), 1.31, IRON, glow=0)
        s.line(k+'Inset', shift(p, n, -.14), p, .94, INK, glow=0)
        s.ring(k+'Lens', p, .55, .086, col, normal=n, n=16, glow=2)
        for j in range(6):
            q = polar(p, u, v, .88, j*tau/6+f*.048)
            s.line(k+'Talon'+str(j), shift(q, n, -.57), shift(q, n, .27),
                   .23, STEEL, glow=0, kind='cone')
            orb(s, k+'Node'+str(j), shift(q, n, .29), .118, col, 2)
        if not end:
            orb(s, 'Charge', p, .11+.43*smooth(f/10), 'FF76A6', 3)
    for j in range(5):
        k = 'Ray'+str(j)+'_'
        a, b = pts[j], pts[j+1]
        u, v = axes(unit(sub(b, a)))
        progress = clamp((f-9-j*7)/7)
        fade = smooth((116-f)/12)
        if progress <= 0 or fade <= 0:
            continue
        tip = lerp(a, b, progress)
        s.line(k+'Core', a, tip, (.105+.018*sin(.47*f))*fade, 'FFDFF6', glow=5)
        # Paired curved filaments meet at each impact without offsetting the core.
        for sign in (-1, 1):
            z = a
            for l in range(1, 10):
                t = l/9
                q = polar(lerp(a, tip, t), u, v, sign*.134*sin(pi*t),
                          5.38*t+f*.24+j)
                s.line(k+'Helix'+str(sign)+'_'+str(l), z, q, .039*fade, PINK,
                       glow=3, lite=sign == 1)
                z = q
        pulse = (f-9-7*j)%35/7
        if pulse < 1:
            orb(s, k+'Packet', lerp(a, b, pulse), .31*fade, 'FF426F', 3)
        impact = f-16-j*7
        r = .38+.61*max(0, 1-max(impact, 0)/8)**2+.12*sin(.61*f+j)
        if j == 4:
            r *= 1.58
        flare(s, k+'Spark', tip, r*fade, PINK, .34+j*.48+.26*sin(.16*f))
        if impact >= 0:
            sparks(s, k+'Burst', b, impact, 13, 1.68, PINK, 11)
            for l in range(6):
                h = (impact*.077+.35*l)%1
                w = polar(shift(b, Y, -.056), X, Z, .13+.84*h, l*tau/6+f*.03)
                orb(s, k+'Sparkle'+str(l), w, .094*(1-h)*fade, PINK, 2, False)


def draw(s, i, f):
    (chain, gravity, portal, thief, maze)[i-6](s, f)
