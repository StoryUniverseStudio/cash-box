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

Then link or append the **Cash box** collection from `Cash box.blend`, and **Cash box key** if you want the key. It has no scripts inside.

It's 30 cm wide, 20 cm deep and 13 cm tall. Move or turn it with its empty, which is at table level. Made and tested in Blender 5.3. Older versions haven't been tested.

## Opening it

**In a ready-made version,** slide the bolt 9.5 mm along X, then turn the **Cash box, lid** empty on X. At -220 degrees the lid rests on the table behind. Nothing holds it halfway, so between about 90 and 220 degrees a real one would fall back.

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
| Painted | Paints the outside | 0 off, 1 on |
| Shown | 0 hides the whole box | 0 or 1 |

- **Boards keep their thickness** at every size, and so does the ironwork.
- **For another colour,** change `Red paint` and `Red paint end grain` under `materials` in the recipe to another paint from [Worn paint](https://github.com/StoryUniverseStudio/paint-worn), and rebuild.
- **Each board, nail and fitting has its own settings** in its modifiers.

![Close-up of the painted box at Hero detail](images/close-up.jpg)

## Where the design comes from

It's a plain working box, meant for the late 1700s and 1800s: boards nailed together, with simple ironwork. The design and size are estimates, not a copy of any particular box.

## What it's made from

| Part | Repository |
|---|---|
| Boards | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) and [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged) |
| Paint | [Worn paint](https://github.com/StoryUniverseStudio/paint-worn), over [Pine wood](https://github.com/StoryUniverseStudio/wood-pine), put on by [Painted side](https://github.com/StoryUniverseStudio/painted-side) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Hinges | [Metal hinge](https://github.com/StoryUniverseStudio/metal-hinge) |
| Lock and key | [Metal lock](https://github.com/StoryUniverseStudio/metal-lock) and [Metal key](https://github.com/StoryUniverseStudio/metal-key) |
| Bolt, staple and plates | [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) and [Metal sheet](https://github.com/StoryUniverseStudio/metal-sheet) |
| Iron | [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Dirt and rust stains | [Weathering](https://github.com/StoryUniverseStudio/weathering) |

The table in the pictures is also [Wooden board](https://github.com/StoryUniverseStudio/wooden-board).

## Rebuilding it

You only need this if you change the design. It's described in one file, `Cash box.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch cash-box --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "cash-box/Cash box.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Cash box:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 1,172,261 |
| Standard | Normal shots | 39,531 |
| Background | Filling a scene | 4,025 |

**Cash box painted** is the same box, painted red outside: `--make "Cash box painted:Standard"`.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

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

- **What the AI did:** wrote the recipe, the parts and the program that builds it, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are from ambientCG, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.3:** now lists Worn paint 1.0.2 and Aged pine 1.0.3. It looks and works the same as before
- **2.1.2:** the hidden shapes that cut its holes no longer show when you link it into a scene. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Cash box.json`, instead of its own scripts. Ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.1.0. It looks and works the same
- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
