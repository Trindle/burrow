# Burrow

A cute PICO-8 metroidvania. You play a small critter exploring a 15x15 underground world, collecting relics that unlock new moves, then facing the Old Grub.

- **Play:** open `burrow_stage3.p8` in PICO-8 (drag it onto the window) and press Ctrl+R.
- **Controls:** arrows to move, Z jump (hold for higher), X dash, up+X ring the chime, down+X stone slam (in the air), down to drop through planks. Gamepads work out of the box.

## How the project is laid out

| File | What it is |
|---|---|
| `game.lua` | All game code: movement, abilities, enemies, boss, saving, drawing. |
| `rooms.py` | Every room, drawn as a 16x16 grid of characters, plus each room's zone. |
| `build.py` | Turns the three files above into a cart. Also holds the sprites (`SPR`), tile flags and music. |
| `burrow_stage3.p8` | The built cart: the 15x15 game in progress. |
| `burrow_stage2.p8` | The finished 10x10 game, kept as it was. |
| `burrow.p8` | The older 38-room build, kept for reference. |
| `tests/` | Headless tests that run the game in plain Lua: route checks, a fuzzer and a boss bot. |

The rooms are not stored in PICO-8's map editor. They're compressed to fit 59 rooms in one cart, and the game unpacks each room as you enter it. So **always edit the source files and rebuild**. Changes made in PICO-8's own code, sprite, map or music editors are overwritten the next time the cart is built.

## Rebuilding the cart

You need Python 3 (from python.org). From this folder, run:

```
python build.py game.lua burrow_stage3.p8
```

The build checks that every room lines up with its neighbours. If an exit doesn't match, it prints `MISMATCH` with the two rooms and stops. If it prints `ok rooms ...`, reload the cart in PICO-8 (Ctrl+R) and play. Your save carries over.

## Editing a room

Each room in `rooms.py` looks like this (later rooms are in the `NEW` and `SKY` dictionaries near the bottom, same format). The pair of numbers is the room's position on the 15x15 map (x across, y down), then its name:

```
(3,7): ("core roots", """
##..############
...
################
"""),
```

Every room must be exactly 16 lines of 16 characters. Exits must match the neighbouring room: an opening on the right edge of one room needs an opening at the same rows on the left edge of the next.

### Character legend

| Char | Tile | Char | Tile |
|---|---|---|---|
| `#` | wall (grass is added on top automatically) | `.` | empty air |
| `-` | one-way plank (jump up through, down to drop) | `^` | spikes |
| `g` | glass wall: solid, but can't be wall-jumped | `w` | water |
| `c` | cracked stone, broken by dashing | `h` | heavy cracked stone, broken by slamming |
| `p` | pink chime block (solid at the start) | `q` | teal chime block (solid after one ring) |
| `D` | Great Door (opens with the first 4 relics) | `X` | final seal (all 6 relics and every orb) |
| `S` | save shrine | `E` | ending marker |
| `B` | beetle | `W` | bat |
| `M` | spore-spitting mushroom | `O` / `I` | thorn ball moving across / up and down |
| `J` | spring | `C` | crumbling block (breaks after you stand on it, comes back) |
| `Z` | dash crystal (refills dash and double jump) | `A` | spider (drops when you pass below, shoots webs) |
| `K` | the Old Grub (boss) | `f` `t` `b` `v` | decoration: flower, grass tuft, background brick, vine |
| `1` | feather (double jump) | `2` | dash boots |
| `3` | moss claws (wall jump) | `4` | chime |
| `5` | stone slam | `6` | bubble charm (swimming) |
| `H` | heart container | `G` | glow orb |

Chime blocks can't be gripped either, so chime puzzles can't be wall-jumped around.

The bottom of `rooms.py` has a **challenge pass** that adds spiders, mushrooms and thorn balls to quiet rooms automatically (the same picks every build), followed by a few hand fixes. To change an enemy it placed, add another `_move(...)` line at the very end, or turn the pass off by adding the room to `SKIP`.

## Tweaking gameplay numbers

These live in `game.lua`. A few useful ones:

- **Jump:** search for `-3.9` (jump speed) and `0.25` (gravity).
- **Dash:** search for `3.5` (speed). The dash lasts 10 frames.
- **Wall jump:** search for `arc` and `1.8` (the kick away from the wall).
- **Boss:** `update_boss()`. Its health is `hp=12`, phases start at 8 and 4 hp, and bats are capped at 4.

PICO-8 has an 8,192-token code limit. Run `info` at the PICO-8 prompt to see how much is left.

## Running the tests (optional)

The tests need Python with `lupa` (`pip install lupa`). From the `tests` folder:

```
python boss_bot.py        # a bot fights the Old Grub
python reach4.py toggle   # route checks for one group of rooms
python fuzz.py            # random play in every room, looking for crashes
```
