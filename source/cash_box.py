"""Where every piece of the box goes. Imported by build.py. Sizes are in metres. The front faces -Y and the box stands on Z = 0."""
import math
import bpy
from live import Live, control, frame, least, number
NAME = 'Cash box'
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); LEFT, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
LONG = control('Length', 'L', .300, .20, .60); DEEP = control('Depth', 'W', .200, .13, .40, tip='Front to back'); HIGH = control('Height', 'H', .130, .095, .30, tip='To the top of the lid')
COINS = control('Coin space', 'C', .085, .045, .30, tip='How wide the small compartment is'); OPEN = control('Lid open', 'A', 0., 0., math.radians(240), 'ANGLE', '0 is closed. At 220 degrees the starting size rests on the table'); LOCKED = control('Locked', 'K', 1., 0., 1., 'FACTOR', '1 is locked. Unlock it before opening the lid'); PAINTED = control('Painted', 'P', 0, 0, 1, 'NONE', '1 paints the outside')
T, BASE, LID = .012, .010, .012   # how thick the boards are
OVER, SIDE = .007, .004           # how far the lid hangs over, at the front and at each end
TOP = HIGH - LID; GAP = .0005     # the top of the walls, and the gap under the lid
WALL = TOP - GAP - BASE; MIDDLE = BASE + WALL / 2
PIN, LEAF, STRAP = .0042, .0018, .022; OUT = PIN * .535 + LEAF   # the hinges: pin, thickness and width, and how far the middle of the pin stands off the wood
PIVOT = (0, DEEP / 2 + OUT, HIGH + OUT)
MOVING = [('lid', frame(X, Y, PIVOT), [('ROTATION', 'x', -math.radians(240), 0.)], 'rotation_euler', 0, -OPEN)]
WOOD = 'Indoor pine'; COLOUR = 'Red'; PAINT = [COLOUR + ' paint', COLOUR + ' paint end grain']   # Red, Green, Black or Yellow
MATERIALS = {'wood-pine-aged/Aged pine': [WOOD, WOOD + ' end grain'], 'forged-iron/Forged iron': ['Forged iron'], 'paint-worn/Worn paint': PAINT}
GROUPS = {'wooden-board/Wooden board': ['Wooden board'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'metal-hinge/Metal hinge': ['Metal hinge'], 'metal-lock/Metal lock': ['Metal lock', 'Keyhole cutter', 'Pocket cutter'], 'metal-sheet/Metal sheet': ['Metal sheet'], 'metal-bar/Metal bar': ['Metal bar'], 'metal-key/Metal key': ['Metal key'], 'weathering/Weathering': ['Contact grime', 'Nail rust']}
HOLE = dict(Keyhole_width=.0075, Keyhole_height=.0175, Slot_width=.0034)
PLATE = .050; KEYHOLE = TOP - .034   # the lock plate, and the height of its keyhole
IRON = {'Metal': 'Forged iron'}


def board(name, length, width, thick, x, y, at, seed, on=None, **k): return dict(name=name, group='Wooden board', set=dict(dict(Length=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0013, Edge_wear=.35, Tool_marks=.3, Knocks=.35, Warp=.0, Cracks=.12, Point_spacing=1.), **k), mat={'Wood': WOOD, 'End grain': WOOD + ' end grain'}, at=frame(x, y, at), on=on)
def iron(name, group, x, y, at, seed, on=None, **k): return dict(name=name, group=group, set=dict(Seed=seed, **k), mat=IRON, at=frame(x, y, at), on=on, iron=True)


def own_groups():   # paints the outside of a board. Every board has its outside facing its own +Z
    g = bpy.data.node_groups.new('Outside paint', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    for name, kind in (('Painted', 'Bool'), ('Edges only', 'Bool'), ('Wood', 'Material'), ('End grain', 'Material'), ('Paint', 'Material'), ('Paint on end grain', 'Material')): I.new_socket(name, in_out='INPUT', socket_type='NodeSocket' + kind)
    N, L = g.nodes.new, g.links.new; gi, go = N('NodeGroupInput'), N('NodeGroupOutput'); go.location = (1100, 0)
    def op(kind, *links, **k):
        n = N(kind); [setattr(n, a, b) for a, b in k.items()]
        for i, v in enumerate(links): L(v, n.inputs[i]) if hasattr(v, 'links') else setattr(n.inputs[i], 'default_value', v)
        return n.outputs[0]
    z = N('ShaderNodeSeparateXYZ'); L(N('GeometryNodeInputNormal').outputs[0], z.inputs[0]); z = z.outputs[2]; both = lambda a, b: op('FunctionNodeBooleanMath', a, b, operation='AND')
    top = op('ShaderNodeMath', z, .6, operation='LESS_THAN'); inside = op('ShaderNodeMath', z, -.6, operation='GREATER_THAN'); there = both(gi.outputs['Painted'], both(inside, op('FunctionNodeBooleanMath', top, op('FunctionNodeBooleanMath', gi.outputs['Edges only'], operation='NOT'), operation='OR'))); geo = gi.outputs[0]
    was = [op('GeometryNodeMaterialSelection', gi.outputs[n]) for n in ('Wood', 'End grain')]
    for old, new in zip(was, ('Paint', 'Paint on end grain')): n = N('GeometryNodeSetMaterial'); L(geo, n.inputs['Geometry']); L(both(there, old), n.inputs['Selection']); L(gi.outputs[new], n.inputs['Material']); geo = n.outputs[0]
    L(geo, go.inputs[0]); return [g]


def outside(p, edges=False): return dict(p, then=[('Outside paint', {'Painted': PAINTED, 'Edges only': edges, 'Wood': WOOD, 'End grain': WOOD + ' end grain', 'Paint': PAINT[0], 'Paint on end grain': PAINT[1]})])


def pieces():
    out = []; front = -DEEP / 2; back = DEEP / 2; n = [0]; inner = DEEP - 2 * T
    def nail(x, y, at, on=None, size=.0052, length=.020, high=.0010, extra=0): n[0] += 1; q = n[0]; out.append(dict(name=f'nail {q}', group='Metal fastener', set=dict(Length=length, Size_1=size, Height_1=high, Shaft_width=.0019, Seed=q % 5 + 1), mat=IRON, at=frame(x, y, at), on=on, nail=True))
    # the box. The front and back cover the ends of the sides
    out.append(dict(outside(board('front', LONG, WALL, T, X, Z, (0, front + T / 2, MIDDLE), 12)), cut=('keyhole cutter', 'staple cutter'))); out.append(outside(board('back', LONG, WALL, T, LEFT, Z, (0, back - T / 2, MIDDLE), 15)))
    for s, name in ((-1, 'left end'), (1, 'right end')):
        out.append(outside(board(name, inner - .0002, WALL - .0006, T, (0, s, 0), Z, ((LONG / 2 - T / 2 - .0004) * s, 0, MIDDLE), 23 + s)))
        for f in (-.36, 0, .36): nail(X, Z, ((LONG / 2 - T / 2) * s, front, MIDDLE + WALL * f)); nail(LEFT, Z, ((LONG / 2 - T / 2) * s, back, MIDDLE + WALL * f))
    out.append(outside(board('bottom', LONG - .001, DEEP - .001, BASE, X, Y, (0, 0, BASE / 2), 31), True))
    for i in range(4):
        for s in (-1, 1): nail(X, (0, -1, 0), ((LONG / 2 - .02) * ((i - 1.5) / 1.5), (DEEP / 2 - T / 2) * s, .0018), high=.0004)   # sunk in, so the box stands flat
    tall = WALL * .72; out.append(board('divider', inner - .0004, tall, .007, Y, Z, (LONG / 2 - T - COINS - .0035, 0, BASE + tall / 2), 37, Edge_radius=.001))
    for s, x in ((-1, X), (1, LEFT)):
        for f in (.25, .75): nail(x, Z, (LONG / 2 - T - COINS - .0035, back * s, BASE + tall * f))
    # the lid, with two battens to keep it flat
    out.append(outside(board('lid board', LONG + 2 * SIDE, DEEP + OVER, LID, X, Y, (0, -OVER / 2, HIGH - LID / 2), 44, 'lid', Edge_wear=.5, Knocks=.5, Edge_radius=.0016)))
    for s, name in ((-1, 'left batten'), (1, 'right batten')):
        x = (LONG / 2 - T - .018) * s; out.append(board(name, inner - .030, .020, .008, Y, LEFT, (x, 0, TOP - .004), 51 + s, 'lid', Edge_radius=.0012))
        for f in (-.38, 0, .38): nail(X, Y, (x, inner * f, HIGH), 'lid', length=.017)
    # the hinges fold over the back edge of the lid
    for s, name in ((-1, 'left hinge'), (1, 'right hinge')):
        x = (LONG / 2 - .060) * s; leaf = .048; hole, margin = .0034, .009; out.append(dict(iron(name, 'Metal hinge', Z, X, (x, *PIVOT[1:]), 3 + s, Angle=OPEN + math.pi / 2, Width=STRAP, Thickness=LEAF, Pin_width=PIN, Length_1=leaf, Length_2=leaf + .012, End_1='Rounded', End_2='Rounded', Taper_1=.15, Taper_2=.15, Holes_1=2, Holes_2=2, Tip_length=.012, Hole_size=hole, Hole_margin=margin), split=('lid', 'Angle')))
        near = OUT + .0009 + max(2 * hole, .006)
        for d in (near, leaf - margin): nail(LEFT, Z, (x, back + LEAF, PIVOT[2] - d), size=.0062, length=.011, high=.0014)
        for d in (near, leaf + .012 - margin): nail(X, Y, (x, PIVOT[1] - d, HIGH + LEAF), 'lid', size=.0062, length=.011, high=.0014)
    # the lock: a plate outside, a cover inside, a bolt, and a staple under the lid that the bolt goes through
    out.append(iron('lock plate', 'Metal lock', X, Z, (0, front, KEYHOLE), 7, Height=PLATE, Width=.046, Thickness=.0016, Holes=2, Hole_size=.0034, Hole_margin=.0065, Keyhole_position=-.004, Cover=False, **HOLE))
    for sx in (-1, 1):
        for sz in (-1, 1): nail(X, Z, (sx * (.023 - .0065), front - .0016, KEYHOLE + .004 + sz * (PLATE / 2 - .0065)), size=.0062, length=.011, high=.0014)
    out.append(iron('lock cover, inside', 'Metal sheet', X, Z, (0, front + T + .0014, TOP - GAP - .0245), 8, Length=.052, Width=.048, Thickness=.0014, Holes=2, Hole_rows=2, Hole_size=.0030, Hole_margin=.0055)); out[-1]['at'] = frame(LEFT, Z, (0, front + T + .0001, TOP - GAP - .0245))
    for sx in (-1, 1):
        for sz in (-1, 1): nail(LEFT, Z, (sx * (.026 - .0055), front + T + .0015, TOP - GAP - .0245 + sz * (.024 - .0055)), size=.0050, length=.008, high=.0010)
    seat = front + .0080   # the middle of the slot in the top edge of the front
    out.append(dict(name='keyhole cutter', group='Keyhole cutter', set=dict(Depth=.03, **HOLE), mat={'Material': WOOD}, at=frame(X, Z, (0, front, KEYHOLE)))); out.append(dict(name='staple cutter', group='Pocket cutter', set=dict(Width=.024, Height=.0100, Depth=.0165), mat={'Material': WOOD}, at=frame(X, Y, (0, seat + .0004, TOP - GAP))))
    out.append(iron('bolt', 'Metal bar', X, Y, (.0125 - LOCKED * .0095, seat, TOP - .0085), 5, Shape='Straight', Length=.013, Bar_width=.0026, Section='Round', Unevenness=.2)); out.append(iron('staple', 'Metal bar', Y, LEFT, (0, seat, TOP + .003), 6, 'lid', Shape='Bow', Length=.0052, Height=.0165, Corner_radius=.0022, Bar_width=.0019, Section='Round', Unevenness=.2))
    out.append(iron('staple plate', 'Metal sheet', X, FRONT, (0, seat, TOP + .0009), 9, 'lid', Length=.044, Width=.0085, Thickness=.0011, End_1='Rounded', End_2='Rounded', Tip_length=.004))
    for s in (-1, 1): nail(X, FRONT, (.0155 * s, seat, TOP - .0002), 'lid', size=.0040, length=.007, high=.0003)
    return out


KEY = dict(name='key', group='Metal key', set=dict(Length=.062, Reach=.021, Bow_length=.017, Bow_width=.021, Bow_thickness=.0034, Bit_length=.0095, Notches=1, Notch_depth=.0035, Collars=1, Seed=2, **HOLE), mat=IRON)
