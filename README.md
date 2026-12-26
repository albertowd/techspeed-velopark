# Techspeed Velopark

<img src="source/track/ui/logo.png" alt="Techspeed, kart equipment" width="300">

The Techspeed Velopark karting circuit in Nova Santa Rita, Brazil, for Assetto Corsa, BeamNG.drive and rFactor 2: ten layouts, from the 227 m kids track to the 2.5 km endurance layout, on the real ground's heights, with the paddock, the race control tower and the trees round it as they are. Download it from [overtake.gg](https://www.overtake.gg/downloads/techspeed-velopark.31817/) or [GitHub's releases](https://github.com/albertowd/techspeed-velopark/releases).

## Video

[![A Christmas race of 10 karts at Techspeed Velopark 0.10.0, in Assetto Corsa](https://img.youtube.com/vi/A4QKUZ_qicI/hqdefault.jpg)](https://youtu.be/A4QKUZ_qicI)

A Christmas race of 10 karts at Techspeed Velopark 0.10.0, from the afternoon into the night, in Assetto Corsa, [on YouTube](https://youtu.be/A4QKUZ_qicI).

## Renders

The track as the Top Race Editor renders it from the build, the same in every game.

[![The whole circuit from above](docs/renders/1-overview.jpg)](docs/renders/1-overview.jpg)

| | |
|---|---|
| [![The 1500's start gantry](docs/renders/2-gantry-1500.jpg)](docs/renders/2-gantry-1500.jpg) | [![The 1000's start gantry](docs/renders/3-gantry-1000.jpg)](docs/renders/3-gantry-1000.jpg) |
| The 1500's start gantry | The 1000's start gantry |

[![The kids track](docs/renders/4-kids.jpg)](docs/renders/4-kids.jpg)

### Screenshots

In the games, from 0.10.0, with Techspeed's rental karts:

| Assetto Corsa | BeamNG.drive |
|---|---|
| ![The 1500's start and its gantry in Assetto Corsa](docs/screens/ac/1-start.jpg) | ![The 1500's start and its gantry in BeamNG.drive](docs/screens/beamng/1-start.jpg) |
| ![The track from above in Assetto Corsa](docs/screens/ac/2-overview.jpg) | ![The track from above in BeamNG.drive](docs/screens/beamng/2-overview.jpg) |
| ![A kart through a corner of the 1500 in Assetto Corsa](docs/screens/ac/3-corner.jpg) | ![A kart through a corner of the 1500 in BeamNG.drive](docs/screens/beamng/3-corner.jpg) |
| ![The 1500's start at night in Assetto Corsa](docs/screens/ac/4-night.jpg) | ![The 1500's start at night in BeamNG.drive](docs/screens/beamng/4-night.jpg) |

## Layouts

| Layout | Length | Direction | Max karts |
|---|---|---|---|
| Techspeed Velopark 1000 | 1004 m | Clockwise | 24 |
| Techspeed Velopark 1500 | 1517 m | Clockwise | 36 |
| Techspeed Velopark 1500 Amateur | 1477 m | Clockwise | 36 |
| Techspeed Velopark 1500 Short | 1129 m | Clockwise | 36 |
| Techspeed Velopark 1500 Short Amateur | 1090 m | Clockwise | 36 |
| Techspeed Velopark 1500 Short 2 | 1217 m | Clockwise | 36 |
| Techspeed Velopark 1500 Short 2 Amateur | 1179 m | Clockwise | 36 |
| Techspeed Velopark 1500 Hotlap | 1517 m | Clockwise | 30 |
| Techspeed Velopark 2500 | 2541 m | Clockwise | 30 |
| Techspeed Velopark Kids | 227 m | Anticlockwise | 3 |

The 1500 is the championship layout, with its pits at the centre building. The 1500 Amateur is the rental layout, with the easier inner corners; the 1500 Short turns in onto the S at the first link and skips the northern loop, and the 1500 Short Amateur is the same with the inner corners; the 1500 Short 2 and Short 2 Amateur turn in at the second link instead. The 1500 Hotlap is the 1500 with its pits at the long pit building, starting just before the line so the first full lap is timed. The 2500 joins the 1500 and the 1000, as raced in the 2 to 12 hour races overnight.

## Download

Download the latest version from [GitHub's releases](https://github.com/albertowd/techspeed-velopark/releases) or from its [overtake.gg page](https://www.overtake.gg/downloads/techspeed-velopark.31817/):

- `techspeed_velopark_ac.7z` for Assetto Corsa;
- `techspeed_velopark_beamng.zip` for BeamNG.drive;
- `techspeed_velopark_rf2.7z` for rFactor 2, from [0.8.5's release](https://github.com/albertowd/techspeed-velopark/releases/tag/v0.8.5): the releases since 0.9.0 have no rFactor 2 version.

They have the same names in every version, so a new download replaces the old one.

See the [changelog](CHANGELOG.md) for what is new in each version.

## Installing

### Assetto Corsa

Unpack the 7z and copy its `techspeed_velopark` folder into `assettocorsa/content/tracks`. If you have an older version in a `techspeed_fueltech_velopark`, `velopark` or `kart_velopark` folder, delete that folder. When updating, delete the old `techspeed_velopark` folder first rather than unpacking over it, as some tools skip files of the same size.

Custom Shaders Patch is recommended. It adds the grass, rain effects, the night lights and the live leaderboard on the start gantry. The track still loads without it, and the start lights still work, but those features are missing.

Servers need this same version of the track. The Kids layout must be added to the server as its own layout.

### BeamNG.drive

Drop the zip in BeamNG's `mods` folder as it is, without unzipping it, and pick Techspeed Velopark in the level menu. The level is the 1500's track, with every layout's start to choose from, and for each layout a time trial (also in BeamNG's Time Trials) and an AI race against up to 35 karts, from a marker at its start. The start gantry's board shows the layout's best ten laps and the race clock, and its lamps follow the countdown. The floodlights come on at night.

### rFactor 2

The rFactor 2 version is 0.8.5's for now ([its release](https://github.com/albertowd/techspeed-velopark/releases/tag/v0.8.5)): it is left out since 0.9.0, as the track's editor now builds it only where rFactor 2 is installed. It runs in rFactor 2's Mod Mode. Unpack the 7z and copy its `techspeed_velopark` folder into `rFactor 2/ModDev/Locations`, then start rFactor 2 in Mod Mode (ModDev) and pick Techspeed Velopark. Every layout is there, with its AI lines, pit lane and timing. The start lights on the gantries light one by one and go out at the start, the gantry's board shows the track's and the layout's names, and the floodlights come on at night. When updating, delete the old folder first.

## Known limits

- The AI lines are generated from the track geometry, not recorded from a driven lap, so AI pace may need tuning.
- rFactor 2: still 0.8.5's version, and only in Mod Mode for now; the track is not yet packed for rFactor 2's normal install (MAS and rFCMP files). Its gantry board and screens are still pictures, as rFactor 2 runs no scripts on a track.

## Track map

Every road and kerb of the track by name (`R17` is road 17, and `17.3` is road 17's kerb number 3), to point at one when reporting a problem. Blue kerbs are concrete, red ones painted ramps, yellow ones round kerbs, and orange ones floor kerbs; green strips are grass pavers. North is up.

[![Track map](docs/track_map.png)](docs/track_map.png)

## Objects map

What stands round the track, by the name the editor gives it: the buildings (`BUILDING_`), the tyre walls (`TYRES_`), the light poles (`POLE_`), the fences (`FENCE_`) and the gates (`GATE_`). Grass, trees, the dirt roads and the pond are background colours.

[![Objects map](docs/objects_map.png)](docs/objects_map.png)

## Credits

Barrier tyre: ["Tire"](https://sketchfab.com/3d-models/tire-44168cfdb8044ea8b242c1734d9cb3f9) by [TahirNilin](https://sketchfab.com/TahirNilin), licensed under [CC Attribution 4.0](http://creativecommons.org/licenses/by/4.0/). Changes made to the model: reduced to fewer sides with hidden faces removed, rescaled, textures reduced in size, and the colour texture cleaned of dirt and stains.

Asphalt: ["Aerial Asphalt 01"](https://polyhaven.com/a/aerial_asphalt_01) by Rob Tuytel, and concrete pavers: ["Brick Pavement 03"](https://polyhaven.com/a/brick_pavement_03) by Charlotte Baglioni, both from Poly Haven, licensed under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

Trees: the bark from ["Bark Blue gum"](https://polyhaven.com/a/bark_bluegum) by Dimitrios Savva, and the leaves from ["Island Tree 01"](https://polyhaven.com/a/island_tree_01) by Rob Tuytel and Rico Cilliers and ["Tree Small 02"](https://polyhaven.com/a/tree_small_02) by Rico Cilliers, all from Poly Haven, licensed under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

Ground: grass, dirt and mud up close from ["Grass004"](https://ambientcg.com/view?id=Grass004) by ambientCG, and ["Red Dirt Mud 01"](https://polyhaven.com/a/red_dirt_mud_01) by Rob Tuytel and ["Muddy Tracks"](https://polyhaven.com/a/muddy_tracks) by Amal Kumar from Poly Haven; the paint's and kerbs' grain from Poly Haven's ["Concrete Floor Painted"](https://polyhaven.com/a/concrete_floor_painted) by Rob Tuytel; all licensed under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

Ground texture: satellite imagery from Google Maps, imagery (c) Google and its providers; the land round the track from Esri World Imagery (Esri, Maxar, Earthstar Geographics); the car circuit, the drag strip and the roads round the track traced with [OpenStreetMap](https://www.openstreetmap.org/copyright)'s, (c) OpenStreetMap contributors. Ground heights: Google's Elevation API, AWS Terrain Tiles and OpenStreetMap.

## Contributing

The track is edited and built with the [Top Race Editor](https://github.com/albertowd/top-race-editor), which makes every game's files from its sources. How the sources are laid out, the tools that made them and how a release is made: see [CONTRIBUTING.md](CONTRIBUTING.md).
