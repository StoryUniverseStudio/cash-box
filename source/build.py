"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: forged-iron, metal-bar, metal-fastener, metal-hinge, metal-key,
metal-lock, metal-sheet, paint-worn, weathering, wood-pine-aged and wooden-board.
Change sizes and where things go in cash_box.py. Don't edit the .blend files by hand.
"""
import bmesh, bpy, os, sys
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import live
import cash_box as model
NAME = model.NAME; BESIDE = os.path.dirname(os.path.dirname(HERE))


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(level):   # linked, so the pictures are only stored once
    got = {}
    for path, names in model.MATERIALS.items():
        end = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]; end = end if os.path.exists(os.path.join(BESIDE, path + end + '.blend')) else ''; got |= load(path + end, 'materials', names, True)
    return got


def groups():
    got = {}
    for path, names in model.GROUPS.items(): got |= load(path, 'node_groups', names, True)   # linked, so a part is only stored once
    for own in model.own_groups() if hasattr(model, 'own_groups') else (): got[own.name] = own
    return got


def modifier(o, group, **k):
    md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; ids = {s.name: s.identifier for s in group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items():
        i = ids[n.replace('_', ' ')]; getattr(md.properties.inputs, i).value = live.number(v)
        if ROOT and isinstance(v, live.Live): live.drive(o, f'modifiers["{md.name}"].properties.inputs.{i}.value', -1, v, ROOT)


def live_limits(e, limits):   # stops a moving part going further than the real one could
    for kind, axis, lo, hi in limits:
        c = e.constraints.new('LIMIT_' + kind); c.owner_space = 'LOCAL'; c.use_transform_limit = True
        for a in 'xyz':
            if kind == 'ROTATION': setattr(c, 'use_limit_' + a, True); setattr(c, 'min_' + a, live.number(lo) if a == axis else 0.); setattr(c, 'max_' + a, live.number(hi) if a == axis else 0.)
            else:
                v = 'xyz'.index(a); [setattr(c, f'use_{s}_{a}', True) for s in ('min', 'max')]; setattr(c, 'min_' + a, e.location[v] + (live.number(lo) if a == axis else 0.)); setattr(c, 'max_' + a, e.location[v] + (live.number(hi) if a == axis else 0.))


ROOT = None   # the control object, in the adjustable file only
spot = lambda p: (p.matrix, p.live) if hasattr(p, 'live') else (p, (0., 0., 0.))


def settle(o, at, up):   # keeps a piece in the right place when the sizes change
    for i, (a, b) in enumerate(zip(at, up)):
        v = a - b
        if ROOT and isinstance(v, live.Live): live.drive(o, 'location', i, v, ROOT)


def lean(o, at):   # keeps a slanted piece pointing at the right place when the sizes change
    if not hasattr(at, 'turns'): return
    o.rotation_mode = 'XYZ'; o.rotation_euler = [live.number(v) for v in at.turns]; [live.drive(o, 'rotation_euler', i, v, ROOT) for i, v in enumerate(at.turns) if ROOT and isinstance(v, live.Live)]


def assemble(s, level, m, g, adjustable=False, painted=False):
    global ROOT
    col = bpy.data.collections.new(NAME); s.collection.children.link(col); mid = bpy.data.objects.new(NAME, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .2; col.objects.link(mid); parents = {None: (mid, Matrix(), (0., 0., 0.))}; shared = {}; ROOT = mid if adjustable else None
    if adjustable: live.add_controls(mid)
    holds = {n: bpy.data.collections.new(f'{NAME}, {n}') for n in ('body ironwork', 'lid ironwork', 'body nails', 'lid nails')}; [col.children.link(c) for c in holds.values()]   # the dirt on each board looks at these
    for name, at, limits, path, index, v in model.MOVING:   # an empty that carries the pieces that move together
        e = bpy.data.objects.new(f'{NAME}, {name}', None); e.empty_display_type = 'ARROWS'; e.empty_display_size = .15; col.objects.link(e); e.parent = mid; at, where = spot(at); e.matrix_local = at; parents[name] = (e, at, where); settle(e, [live.number(v) if path == 'location' and i == index else v for i, v in enumerate(where)], (0., 0., 0.))
        if ROOT: live.drive(e, path, index, v, ROOT)
        else: live_limits(e, limits)
    for p in model.pieces():
        o = bpy.data.objects.new(f'{NAME}, {p["name"]}', bpy.data.meshes.new(f'{NAME} {p["name"]}')); (holds[('lid ' if p.get('on') == 'lid' else 'body ') + ('nails' if p.get('nail') else 'ironwork')] if p.get('nail') or p.get('iron') else col).objects.link(o); up, at, base = parents[p.get('on')]; here, where = spot(p['at']); o.parent = up; o.matrix_local = at.inverted() @ here; settle(o, where, base); lean(o, p['at']); o.scale = p.get('scale', (1, 1, 1)); k = dict(p['set']); fixed = p.get('detail')
        if 'cutter' not in p['group']: k['Detail'] = level if not fixed or level == 'Background' else fixed
        modifier(o, g[p['group']], **k, **{a: m[b] for a, b in p['mat'].items()}); [modifier(o, g[e], **{b: painted if b == 'Painted' and not adjustable else m[c] if isinstance(c, str) else c for b, c in w.items()}) for e, w in p.get('then', ())]; shared[o.name] = None if p.get('cut') or p.get('then') else (p['group'], str(sorted(k.items())), str(p['mat']))
        if 'cutter' in p['group']: o.hide_render = True; o.display_type = 'WIRE'; o.hide_set(True)
        elif adjustable: [live.drive(o, a, -1, 1 - live.SHOWN, mid) for a in ('hide_render', 'hide_viewport')]
    for p in model.pieces():   # the holes go right through the wood, and then dirt collects round the iron
        o = bpy.data.objects[f'{NAME}, {p["name"]}']; part = 'lid ' if p.get('on') == 'lid' else 'body '
        for c in p.get('cut', ()): b = o.modifiers.new(c.capitalize(), 'BOOLEAN'); b.object = bpy.data.objects[f'{NAME}, {c}']; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'
        if level == 'Background': continue
        if p['group'] == 'Wooden board': modifier(o, g['Contact grime'], Ironwork=holds[part + 'ironwork'], Up_from=mid, Seed=p['set']['Seed'] * 1.7, Grime_reach=.0013, Stain_length=.007, Edge_dirt=.8); shared[o.name] = None
        elif p.get('iron'): modifier(o, g['Nail rust'], Nails=holds[part + 'nails']); shared[o.name] = None
    key = bpy.data.collections.new(f'{NAME} key'); s.collection.children.link(key); p = model.KEY; o = bpy.data.objects.new(f'{NAME} key', bpy.data.meshes.new(f'{NAME} key')); key.objects.link(o); modifier(o, g[p['group']], Detail=level, **p['set'], **{a: m[b] for a, b in p['mat'].items()}); o.location = (.06, -.17, .0044); o.rotation_euler.z = .35; shared[o.name] = None
    return col, shared


def bake(o):   # swaps an object for the mesh its modifiers make
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = o.data.name + ' mesh'
    bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free()
    if gaps or vol <= 0 or not len(me.polygons): sys.exit(f'{o.name} is not a closed surface: {gaps} gaps')
    used = sorted({f.material_index for f in me.polygons})
    if any(i >= len(me.materials) or not me.materials[i] for i in used): sys.exit(f'{o.name} has faces with no material')
    keep = []; [keep.append(me.materials[i]) for i in used if me.materials[i] not in keep]; to = {i: keep.index(me.materials[i]) for i in used}; idx = [to[f.material_index] for f in me.polygons]; me.materials.clear(); [me.materials.append(x) for x in keep]; me.polygons.foreach_set('material_index', idx); return me


def halves(o, setting, other):   # in the ready-made files, half of each hinge follows the lid
    inputs = o.modifiers[0].properties.inputs; i = next(s.identifier for s in o.modifiers[0].node_group.interface.items_tree if s.item_type == 'SOCKET' and s.name == setting); whole = bake(o); was = getattr(inputs, i).value; getattr(inputs, i).value = was + .5; o.update_tag(); bpy.context.view_layer.update(); turned = bake(o); getattr(inputs, i).value = was; o.update_tag(); bpy.context.view_layer.update()
    goes = [(a.co - b.co).length > 1e-6 for a, b in zip(whole.vertices, turned.vertices)]; bpy.data.meshes.remove(turned); parts = [whole, whole.copy()]
    for me, keep in zip(parts, (False, True)): bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[v for v, q in zip(bm.verts, goes) if q != keep], context='VERTS'); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); bm.to_mesh(me); bm.free(); sys.exit(f'{o.name} did not split cleanly') if gaps or not len(me.polygons) else None
    n = bpy.data.objects.new(o.name + ', lid half', parts[1]); o.users_collection[0].objects.link(n); at = o.matrix_world.copy(); n.parent = other; n.matrix_local = other.matrix_world.inverted() @ at; return parts[0]


def reuse(me, group, level, painted):   # links to the same shape if a part's repository or the painted box has it
    files = [os.path.join(OUT, f'{NAME} painted - {level}.blend')] * (not painted) + [os.path.join(BESIDE, f'{path} - {level}.blend') for path, names in model.GROUPS.items() if group in names]; got = live.twin(me, files)
    if not got: return me, None
    bpy.data.meshes.remove(me); return got


def save(name): bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def tidy(): [bpy.data.materials.remove(x) for x in list(bpy.data.materials) if not x.library]


if 'Master' in os.environ.get('LEVELS', 'Master'): s = fresh(); col, _ = assemble(s, 'Standard', materials('Standard'), groups(), True); col.asset_mark(); bpy.data.collections[f'{NAME} key'].asset_mark(); bpy.context.view_layer.update(); wrong = [o.name for o in bpy.data.objects if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid or not f.driver.is_simple_expression]; sys.exit(f'Broken controls: {wrong}') if wrong else None; tidy(); save(NAME); print('BUILT', NAME, len(col.objects), 'objects')   # every piece keeps its own settings
for painted, level in [(p, v) for p in (True, False) for v in ('Hero', 'Standard', 'Background')]:   # the light ones: fixed shapes. The painted box comes first, because the plain one links to its shapes
    if level not in os.environ.get('LEVELS', 'Hero Standard Background'): continue
    s = fresh(); col, shared = assemble(s, level, materials(level), groups(), painted=painted); bpy.context.view_layer.update(); made = {}; swaps = []; key = bpy.data.collections[f'{NAME} key']; split = {f'{NAME}, {p["name"]}': p['split'] for p in model.pieces() if p.get('split')}; everything = lambda: [*col.all_objects, *key.objects]
    for o in [o for o in everything() if o.type == 'MESH' and o.modifiers and o.display_type != 'WIRE']:   # identical pieces, such as nails, share one mesh
        same = shared[o.name] or o.name
        if same not in made: made[same] = reuse(halves(o, *split[o.name][1:], bpy.data.objects[f'{NAME}, {split[o.name][0]}']) if o.name in split else bake(o), o.modifiers[0].node_group.name, level, painted)
        swaps.append((o, made[same]))
    for o, (me, own) in swaps: old = o.data; o.modifiers.clear(); live.wear_mesh(o, me, own); bpy.data.meshes.remove(old) if not old.users else None
    for o in [o for o in everything() if o.name.endswith(', lid half')]: half = o.data; o.data = bpy.data.meshes.new('unused'); live.wear_mesh(o, *reuse(half, 'Metal hinge', level, painted))   # removing a shape would remove what uses it
    [bpy.data.objects.remove(o) for o in [o for o in everything() if o.display_type == 'WIRE' and o.type == 'MESH']]
    for x in [x for x in bpy.data.node_groups if not x.library]: bpy.data.node_groups.remove(x)
    tidy(); live.drop_unused(); col.asset_mark(); key.asset_mark(); mesh = [o for o in everything() if o.type == 'MESH']; print('BUILT', level, NAME, 'painted' * painted, '|', len(mesh), 'pieces,', len({o.data.name for o in mesh}), 'different shapes,', sum(len(d.polygons) for d in {o.data for o in mesh}), 'faces,', len({o.data for o in mesh if not o.data.library}), 'shapes stored here'); save(f'{NAME}{" painted" * painted} - {level}')
