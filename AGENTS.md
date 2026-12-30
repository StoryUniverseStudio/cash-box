# Cash box: notes for AI agents

An assembly of 67 separate objects that follow one control object. It holds no shape code of its own: every piece comes from another repository. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Cash box.json` | The recipe: every setting, part and position. **This is the master** |
| `Cash box.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Cash box** empty is under the middle of the box, at table level. The front faces -Y.
- **Collections:** `Cash box`, with body and lid ironwork and nails inside it, and `Cash box key`.
- **Lid:** everything on it is a child of the empty `Cash box, lid`, which turns on X. Negative is open. The lid itself is `Cash box, lid board`.
- **Hinges** are split in ready-made versions, so that `, lid half` can follow the lid.
- **Bolt:** in a ready-made version, slide `Cash box, bolt` to unlock it. Its `motion` property says which way and how far, and the one on `Cash box, lid` gives the lid's limits.
- **Key:** it matches the keyhole. To put it in, use the lock plate's matrix, turned 90 degrees around Y.
- **Inside:** the floor is at .010. The coin compartment is on the right.

## Known traps

- **Nothing stops impossible positions.** The lid opens while locked, and at other sizes it can go through the table at 220 degrees.
- **Dirt looks at the ironwork collections,** so keep new ironwork in the right one.
- **Painted faces are chosen by each board's own +Z,** which has to point outwards. [Painted side](https://github.com/StoryUniverseStudio/painted-side) does this.
- **Keyhole sizes** are shared by the lock, cutter and key. Change them together.
- **Coin space** isn't limited by Length.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Cash box.json`, then follow the shared guide. Check several sizes, open and closed, and look for gaps and collisions.
