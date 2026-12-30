# Cash box: notes for AI agents

An assembly of 67 separate objects that follow one control object. It holds no shape code of its own: every piece comes from another repository. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Cash box.blend` | The adjustable assembly |
| `Cash box - *.blend`, `Cash box painted - *.blend` | The starting size as plain meshes |
| `source/cash_box.py` | Where every piece goes, and the paint. **This is the master** |
| `source/live.py` | Turns sizes into drivers. The same file is in our other assemblies |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy, math

with bpy.data.libraries.load("Cash box.blend", link=False) as (src, dst):
    dst.collections = ["Cash box"]
bpy.context.scene.collection.children.link(dst.collections[0])
box = bpy.data.objects["Cash box"]
box["Length"] = 0.36
box["Locked"] = 0.0
box["Lid open"] = math.radians(220)
box["Painted"] = 1
box.update_tag()
bpy.context.view_layer.update()
```

- **Call `update_tag()`** after setting values from a script, or nothing moves.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or its parts and materials are missing.
- Units are metres, and angles are radians.

## What to rely on

- **Origin:** the **Cash box** empty is under the middle of the box, at table level. The front faces -Y.
- **Collections:** `Cash box`, with body and lid ironwork and nails inside it, and `Cash box key`.
- **Lid:** everything on it is a child of the empty `Cash box, lid`, which turns on X. Negative is open. The lid itself is `Cash box, lid board`.
- **Hinges** are split in the ready-made files, so that `, lid half` can follow the lid.
- **Bolt:** in the ready-made files, add .0095 to the X of `Cash box, bolt` to unlock it.
- **Key:** it matches the keyhole. To put it in, use the lock plate's matrix, turned 90 degrees around Y.
- **Inside:** the floor is at .010. The coin compartment is on the right.

## Known traps

- **Everything is linked, not copied.** To change a part, change its own repository. Then rebuild here, because the painted ready-made files hold finished shapes.
- **The plain ready-made files link to the painted ones,** and hold no shapes. The build makes the painted ones first. Materials are set on the objects, not the meshes.
- **To use it inside something else,** link its collection and make a library override, with `collection.override_hierarchy_create(scene, view_layer, do_fully_editable=True)`. Changed settings are then kept. To hide it, set or drive **Shown** on its control object. Drivers added to its other pieces are lost when the file is saved.
- **Nothing stops impossible positions.** The lid opens while locked, and at other sizes it can go through the table at 220 degrees.
- **Dirt looks at the ironwork collections,** so keep new ironwork in the right one.
- **Painted faces are chosen by each board's own +Z,** which has to point outwards.
- **Keyhole sizes** are shared by the lock, cutter and key in `HOLE`.
- **Drivers must stay simple,** or they stop working on other computers.
- **Coin space** isn't limited by Length.

## Change it

1. To change the shape of a part, change that part's repository. To change what goes where, edit `source/cash_box.py`.
2. Get every repository it needs with `asset_tool.py fetch cash-box --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps.
4. Check several sizes, open and closed, and render the lock and hinges.
5. Keep object, collection and setting names the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
