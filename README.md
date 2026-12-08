# Mushihime-Sama Futari KDL Arrange

A gameplay mod of **Mushihime-Sama Futari Ver 1.5** (CAVE, 2006) that brings Ketsui-style chip scoring to Futari. It runs on original CV1000 hardware, on MiSTer (ikacore_CV1k) and in MAME. ROM file sizes are unchanged.

This repository contains **no game data**: only IPS patches, a build script and a MiSTer `.mra`. You need your own copy of the MAME `futari15` set.

## What's different

- **Arrange mode** (built on Maniac) is the only mode on the mode-select screen.
- **Chips instead of ambers.** Destroyed enemies drop Ketsui-style chips worth 1–5. The value depends on how close your ship was to the enemy (1: 131 px or more, 2: 111–130, 3: 91–110, 4: 76–90, 5: 75 or less). Every chip from one kill or bullet cancel shares one value, locked in at the kill.
- **Stage-end bosses** drop nothing but 5s.
- **Meter (top left).** Chips add their value to it. Dying sets it to 0, and a bomb halves it.
- **Button 4.** When the meter is full (green), Button 4 resets it and turns every bullet on screen into a "10" chip for 96 frames (5,000 points each, +10 meter). Each use raises the full point by 500 (2,500 → 3,000 → 3,500 …), and dying resets it to 2,500. A character voice plays when the meter turns green and on each cancel.
- **End-of-stage tally.** It counts up your 1s–5s like Maniac's gems. A stage bonus ranks the five chip values by how many of each you collected; each value earns value × 30,000 / 15,000 / 10,000 / 5,000 / 2,500 by rank. Boss 5s don't count toward the tally.
- **Extends** at 25,000,000 and 55,000,000.
- **Attract mode** shows the Arrange ranking only. High scores are saved as in the original game.
- Title-screen badge, boot text and labels are updated.

## You need

The MAME set **`futari15`** (Mushihime-Sama Futari Ver 1.5, 2006/12/8 MASTER VER. 1.54) with these files:

| File | Original CRC32 | Patched CRC32 | Patch |
|---|---|---|---|
| `futari15_u2` | `b9eae1fc` | `b9eae1fc` | unchanged |
| `futari15_u4` | `e8c5f128` | `1d497e3d` | `patches/futari15_u4.ips` |
| `u23` | `39f1e1f4` | `aa496458` | `patches/u23.ips` |
| `u24` | `c631a766` | `cdb91d24` | `patches/u24.ips` |

## Build it

### Option A: build script (Python 3, any OS)

```
python make_kdl.py path/to/futari15.zip out
```

The script finds the files in your zip by checksum, so their names inside the zip don't matter. It applies the patches and checks every result against the patched CRC32 above. It then writes:

- `out/futari15kdl.zip` for MiSTer
- `out/futari15.zip` for MAME

### Option B: any IPS patcher

Desktop patchers such as Floating IPS or Lunar IPS work, and so do browser patchers such as [RomPatcher.js](https://www.marcrobledo.com/RomPatcher.js/), which patches locally without uploading your files.

1. Extract `futari15_u4`, `u23` and `u24` from your `futari15` zip.
2. Patch each file with its matching patch, one at a time:
   - `futari15_u4.ips` → `futari15_u4`
   - `u23.ips` → `u23`
   - `u24.ips` → `u24`
3. Check that each result's CRC32 matches the patched value in the table above. A mismatch means the wrong file was patched or your set is a different version.
4. Save each result under its exact original name. Some patchers add "(patched)" or an extension; rename it back.
5. Zip the three patched files together with your unchanged `futari15_u2`, with no folders inside, as `futari15kdl.zip`.

## Install

**MiSTer (ikacore_CV1k):** copy `futari15kdl.zip` to `games/mame/` and `Mushihime-Sama Futari KDL Arrange.mra` to `_Arcade/`.

**MAME:** use the patched files in place of the originals in a `futari15` set. MAME reports wrong checksums and runs it anyway.

**Original hardware:** program the patched `futari15_u4`, `u23` and `u24` in place of the originals.

## Notes

- Everything is designed to stay compatible with real CV1000 hardware and has been tested on MiSTer.
- The patches contain the mod's own code and graphics, chip artwork and the chip pickup sound adapted from Ketsui, and a cancel "whoosh" sound effect. They contain no data from Futari itself.
- Mushihime-Sama Futari and Ketsui are © CAVE. This is an unofficial fan modification, not affiliated with or endorsed by CAVE.
