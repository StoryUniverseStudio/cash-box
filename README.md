# Cash box

A small nailed pine cash box for Blender, with a working lid, lock and key, bare or painted.

![A bare box, open, and a painted one, closed](images/preview.jpg)

- **It works:** the lid opens on its hinges, and a bolt slides through a staple to lock it
- **Adjustable:** change the size, and the nails, hinges and lock stay in the right places
- **Every piece is separate:** boards, nails, hinges, lock and key
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/cash-box
python3 asset-format/asset_tool.py fetch cash-box
```

Then append the **Cash box** collection from the file you need, and **Cash box key** if you want the key:

| File | For | Faces |
|---|---|---|
| `Cash box - Hero.blend` | Close-ups | 1,172,261 |
| `Cash box - Standard.blend` | Normal shots | 39,531 |
| `Cash box - Background.blend` | Filling a scene | 4,025 |
| `Cash box painted - Hero.blend`, and Standard and Background | The same, painted red outside | The same |
| `Cash box.blend` | Changing the size | |

**Keep the painted files beside the plain ones.** The plain ones use their shapes, with other materials.

It's 30 cm wide, 20 cm deep and 13 cm tall. Move or turn it with its empty, which is at table level. Made and tested in Blender 5.3. Older versions haven't been tested.

## Opening it

**In the ready-made files,** slide the bolt 9.5 mm along X, then turn the **Cash box, lid** empty on X. At -220 degrees the lid rests on the table behind. Nothing holds it halfway, so between about 90 and 220 degrees a real one would fall back.

**In `Cash box.blend`,** use the settings below.

![The slot, the cover and the divider](images/lock-inside.jpg)

## Changing it

Open `Cash box.blend`, select the **Cash box** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Length | Left to right | 20 to 60 cm |
| Depth | Front to back | 13 to 40 cm |
| Height | To the top of the lid | 9.5 to 30 cm |
| Coin space | Width of the small compartment. Keep it well under the length | 4.5 to 30 cm |
| Lid open | 0 is closed. At 220 degrees the starting size rests on the table | 0 to 240 degrees |
| Locked | 1 is locked. Unlock it before opening the lid | 0 to 1 |
| Painted | 1 paints the outside | 0 or 1 |
| Shown | 0 hides the whole box | 0 or 1 |

- **Boards keep their thickness** at every size, and so does the ironwork.
- **For another colour,** change `COLOUR` in `source/cash_box.py` to Green, Black or Yellow, and rebuild.
- **Each board, nail and fitting has its own settings** in its modifiers.

![Close-up of the painted box at Hero detail](images/close-up.jpg)

## Where the design comes from

It's a plain working box, meant for the late 1700s and 1800s: boards nailed together, with simple ironwork. The design and size are estimates, not a copy of any particular box.

## What it's made from

| Part | Repository |
|---|---|
| Boards | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) and [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged) |
| Paint | [Worn paint](https://github.com/StoryUniverseStudio/paint-worn), over [Pine wood](https://github.com/StoryUniverseStudio/wood-pine) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Hinges | [Metal hinge](https://github.com/StoryUniverseStudio/metal-hinge) |
| Lock and key | [Metal lock](https://github.com/StoryUniverseStudio/metal-lock) and [Metal key](https://github.com/StoryUniverseStudio/metal-key) |
| Bolt, staple and plates | [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) and [Metal sheet](https://github.com/StoryUniverseStudio/metal-sheet) |
| Iron | [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Dirt and rust stains | [Weathering](https://github.com/StoryUniverseStudio/weathering) |

The table in the pictures is also [Wooden board](https://github.com/StoryUniverseStudio/wooden-board).

## Rebuilding it

`python3 asset-format/asset_tool.py fetch cash-box --build` gets everything needed. Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and exact versions of what this needs are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials use these.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are from ambientCG, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
