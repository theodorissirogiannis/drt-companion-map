# DRT Companion Map

[![Modrinth](https://img.shields.io/badge/Modrinth-drt--companion--map-1bd96a)](https://modrinth.com/mod/drt-companion-map)

The world map of the **Dungeon Realms** server for the [DRT Companion](https://modrinth.com/mod/drt-companion) mod
([source](https://github.com/theodorissirogiannis/drt-companion-public)). Install the mod, then this map pack from
[Modrinth](https://modrinth.com/mod/drt-companion-map).

> Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
> Not affiliated with or endorsed by Dungeon Realms.

## What is in the jar

The jar holds **data only, no code**: map tile images and marker data, plus `pack.mcmeta`, `fabric.mod.json` and the icon.
This repository holds the same files unpacked, so anyone can check that the download is what it says.

```
pack/
  fabric.mod.json, pack.mcmeta
  assets/drtcompanionmap/icon.png
  assets/drtcompanion/mappack/
    pack.json
    <world>/<zoom>/r.<x>.<y>.png        map tiles
    <world>/observations/*.json|jsonl   markers: chests, ores, spawns, elites, NPCs, regions, points of interest ...
build.py   builds the jar from pack/
verify.py  compares a jar with pack/
```

No player names, sessions or servers are in the data: those fields are removed before a map version is published.

## Verify a download

You need Python 3.

1. Download the jar from Modrinth.
2. `python3 verify.py drt-companion-map-<version>.jar`

It checks that the jar has exactly the files of `pack/`, each byte for byte, and no code (`.class`) or nested jar. It exits
0 on a match. It also says whether the jar is byte-identical to a fresh build; compressed bytes can differ between zlib
builds, so the contents are what counts.

To build the jar yourself: `python3 build.py` writes `drt-companion-map-<version>.jar` and prints its SHA-256.

## Updates

Each map version is one commit with the tag `v<version>`. The commit holds the full new `pack/`.

## Bugs

Open an [issue](https://github.com/theodorissirogiannis/drt-companion-public/issues) on the mod's tracker.

## Licence

The map data is not open: all rights reserved. It is Dungeon Realms' content, used with a Dungeon Realms administrator's
permission, for use with DRT Companion only, and removed if Dungeon Realms asks. `build.py` and `verify.py` are under the
[MIT licence](LICENSE). See [NOTICE](NOTICE).
