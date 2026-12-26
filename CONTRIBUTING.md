# Contributing to Techspeed Velopark

How the track is made, for anyone changing it. Playing it? See the [README](README.md).

The track is made from its sources in [source/](source), its layouts in [source/track](source/track); its [README](source/track/README.md) is the one that ships with it. The [Top Race Editor](https://github.com/albertowd/top-race-editor) edits the track and builds every game from the sources, Assetto Corsa, BeamNG.drive and rFactor 2 (see [Building](#building)), and `release.ps1` makes a release with it (see [Making a release](#making-a-release)). From 0.9.0 a release is Assetto Corsa and BeamNG.drive only: the editor builds rFactor 2 only where rFactor 2 is installed (its ModMgr), which the Release action's runner is not.

What changed in each version is in the [CHANGELOG](CHANGELOG.md): note each change under the next version's section at its top, one line per change, written for the players: what they will see or feel, not how it was made. What is still to be done is in the [TODO](TODO.md), in the same format: move an item to the changelog when it is done.

The track's data is in the editor's format, the same for every game: the editor's [TRACK_FORMAT.md](https://github.com/albertowd/top-race-editor/blob/main/TRACK_FORMAT.md) describes it, as the editor reads and writes it.

## Folders

| Folder | What is in it |
|---|---|
| `source/` | The track's sources: models, textures, the map, the bumps, the lights and track files, that the editor builds each game from. See [Sources](#sources). |
| `track/` | What the build makes of the sources: `track/models/` (not committed, made again every build) and `track/ac/` (the layouts' AI lines). |
| `tools/` | The tools beside the editor: the track and objects maps, the Techspeed brand and the README's renders. See [Tools](#tools). |
| `tools/reference/` | The editor's track file (`track.json`), the terrain, the real ground's heights and pictures it is made from (`elevation/`, `surroundings/`), and photos of the real track (`site/`); onboard videos, kept locally only (`video/`, see its README). |
| `docs/` | The README's renders in `renders` (see [Renders](#renders)), its screenshots of each game in `screens/ac` and `screens/beamng` (the overtake.gg page uses the Assetto Corsa ones too), and the track and objects maps below. |
| `overtake/` | The overtake.gg description. |
| `video/` | The race video's settings (`race.toml`) and the camera app the recorder puts in Assetto Corsa. See [The race video](#the-race-video). |
| `.github/workflows/` | The Release action: lints the tools, then builds Assetto Corsa and BeamNG.drive with a release of the editor. |
| `pyproject.toml`, `.pre-commit-config.yaml` | The tools' lint, Ruff, and the hook that runs it before every commit. See [Linting and SonarQube](#linting-and-sonarqube). |
| `docker-compose.yml`, `sonar-project.properties` | A SonarQube server on this machine, to scan the tools' code. |

The source models (`.glb`, `.kn5`, `.dds`) and the textures in `source/textures` are stored with Git LFS, as some are over GitHub's 100 MB file limit. Install [Git LFS](https://git-lfs.com) before cloning.

## Track map

Every road and kerb of the track by name, to point at one when talking about a change. Roads are the `1ROAD_` meshes of `track.kn5`, as the editor names its roads (`R17` is `1ROAD_17`, the kids track's `RKIDS_0` is `1ROAD_KIDS_0`). Kerbs are the `1KERB_KERB_` meshes of `track_kerbs.kn5`, by their road and number along it (`17.3` is `1KERB_KERB_E_17_3`). Blue kerbs are concrete, red ones painted ramps, yellow ones round kerbs, and orange ones floor kerbs. The map shows the track as it lies on the ground, north up (`tools/compass.py`, which every picture of the track from above shares).

[![Track map](docs/track_map.png)](docs/track_map.png)

After changing the track, `python tools/track_map.py` draws it again from the Assetto Corsa build in `build/ac`.

## The editor

The track is edited with the [Top Race Editor](https://github.com/albertowd/top-race-editor), its own project beside this one: open this folder in it (it reads `tools/reference/track.json`). Its track file holds the roads and their rumbles; the objects (the grid, pit boxes, cones, light poles, tyre walls, buildings, the parked karts); each layout's places (its grid, pits, hotlap start, timing gates and, for rFactor 2, its safety car's start), racing lines and TV cameras; the paint marks, the paint wear and the rubber; and the trees. The bumps are in `source/bumps.json` and the terrain in `tools/reference/terrain/`. Its engine is the track's build: what it saves is what every game is made from.

## Objects map

What stands round the track, by name, to point at one when talking about a change: each object by its name in the editor (`tools/reference/track.json`'s objects: `BUILDING_RACE_CONTROL`, `TYRES_50`, `POLE_3`, `FENCE_WEST`), drawn as the Assetto Corsa build has it. Grass, trees, the dirt roads and the pond are only background colours, the trees too many to draw each.

[![Objects map](docs/objects_map.png)](docs/objects_map.png)

After changing what stands round the track, `python tools/objects_map.py` draws it again from the Assetto Corsa build in `build/ac`.

## Renders

The README's renders (`docs/renders`) are the track as the editor renders it, from the Assetto Corsa build in `build/ac`: the whole circuit from above, the 1500's and the 1000's start gantries, and the kids track. After a build, `node tools/readme_renders/render.mjs` renders them again, with the editor beside this repository (`../top-race-editor`, its packages installed): its own renderer, in its Electron.

## The terrain

The ground the track lies on is a folder of its own, `tools/reference/terrain/`, made first in the build, before the roads and everything standing on the map. Its `terrain.json` says where the track lies (`tools/reference/elevation/location.json`), its satellite picture and ground photo, the files of the real ground's heights (Google's, in `tools/reference/elevation/` and `tools/reference/surroundings/`), the filters that take the tops of trees and buildings out of them (their rules, and areas drawn as ground or not ground), and the edits to the ground, in order (a raster of metres added, or a shape made flat, raised or lowered, or smoothed). The middle buildings' platform, the pits and the shed are its first edit, `paddock_platform.npz`. The ground under the tent north of the pit building, level out past its north edge, is the next, `tent_pad.npz` (`tools/tent_pad.py`). Its `far` is the land round the map out to 16 km, from the far heights and pictures in `tools/reference/surroundings/`.

What is paved past the kart tracks is `track.json`'s paved areas, plain asphalt with nothing on it: `AUTODROME_*` (the car circuit, the drag strip and their paddock), `LOT_*` (the car parks and the yards), `STREET_*` (the highway, its ramps and the paved streets) and `LANE_*` (the dirt roads past the map's edge). The asphalt between the two pit lanes, under the pit building and the tent, is one too, `PADDOCK_PITS`, in the lanes' own asphalt. They were traced on the satellite pictures, the roads from OpenStreetMap's. The wider picture (`surroundings.jpg`) lies about a degree turned from the ground photo, 14 m at the photo's corners: the areas follow the photo inside it and ease to the wider picture's place by 950 m out. The editor shows and edits it.

Its build writes the original heights (`original.png`), the filtered ones (`filtered.png`) and the ground with its edits (`ground.png`), 16 bit, their scales in `heights.json`, and every height with why a filter took it out (`points.json`). The roads' heights are taken from that ground, so an edit to the terrain records them again and runs every step after it.

## Materials and textures

The track's data is game-neutral: each game's build makes that game's files from it.

- **Materials:** `source/materials.json` holds the track's own materials by name: their textures, how see-through each is,
  the ground it is driven as, and under `targets.ac` Assetto Corsa's shader and values. The models keep only
  each material's name. The editor's own library (its `models/library`: the materials, textures, light series and
  grounds its models use) lies under this one: the track keeps only its own and what it draws differently (its
  Techspeed banner, pit signs and HotLap page), and the editor's of the same name give the rest.
- **Textures:** PNG (or JPEG), in `source/textures`, normal maps green up. A texture keeps its AC name
  (X.dds), and its file is X.png. Each game's build makes the files it reads: Assetto Corsa's and rFactor 2's
  DDS, in each texture's format as the library records it (AC's normal maps green down again), BeamNG's as they
  are kept.
- **Surfaces:** `source/surfaces.json`, the kinds of ground and what each game calls them.

## Sources

| Path | What it is |
|---|---|
| `tools/reference/track.json` | The editor's track file: the track's settings, the roads, the objects, the layouts' places, models and TV cameras, and the trees. |
| `source/models/<name>.glb` | The hand-made models, as glTF binaries, which Blender opens. They still keep what Assetto Corsa needs that glTF has no place for under `kn5` in their custom properties. |
| `track/models/` | Every model of the track as the build makes it (`track`, `track_kerbs`, `track_lines`, `track_objects`, `track_trees`, the gantries and each layout's own), with what it works out beside them (`places.json`, the trees). Not committed: the editor's build makes them from the sources every time, the Release action's too. |
| `track/ac/` | The layouts' AI lines. The AC build lays them over `source/track`, and writes each layout's model list (`models_<layout>.ini`) from `tools/reference/track.json`'s `layouts`. |
| `source/textures/` | The textures, each once, which the materials point at. |
| `source/track/` | The rest of the track as it ships in Assetto Corsa: layouts, AI lines, ui, the Custom Shaders Patch's own settings (the build adds the lights, the materials' night and the screens) and README. |
| `source/lights.json` | The light series, and the lights and screens placed by hand. |
| `source/materials.json`, `source/surfaces.json` | The material library and the kinds of ground (see [Materials and textures](#materials-and-textures)). |
| `source/bumps.json` | The hand-made bumps, drawn in the editor's Bumps tool. |
| `source/textures/ground_covers.png` | Where the build reads what is grass and what is earth (the track file's `ground.covers`), made by `tools/ground_covers.py`. The games' ground is painted from it; the editor shows the photo. |
| `source/map/` | The map's pictures and heights the editor shows the track over, fetched with its API keys. |

The hand-made models, each holding one kind of thing:

| Model | What it holds |
|---|---|
| `velopark.glb` | The ground (near and far), the track's roads and pavers, the edges easing down to the grass, the invisible walls along the track, the cones every layout has. |
| `velopark_kerbs.glb` | The kerbs, with their beds and skirts. |
| `velopark_runoffs.glb` | The asphalt, pavers and grass laid round the track's edges: run-offs, patches, islands, the asphalt round the vp_1000's corners. |
| `velopark_lines.glb` | Every line painted on the track: edge lines, junction lines, grids and their numbers, pit boxes, the car park's bays. |
| `velopark_tyres.glb` | The tyre walls, each with its wall to hit. |
| `velopark_poles.glb` | The light poles, their tyre rings and walls. |
| `velopark_paddock.glb` | The paddock's asphalt (the pits, the car park, the middle) and the infield paths; the old buildings not made again. |
| `velopark_outside.glb` | The buildings, fences, stands, dirt roads and the rest round the track. |
| `velopark_kids.glb` | The kids track's roads, kerbs and gate. |
| `velopark_gantry_*.glb` | The start gantries, working (`velopark_gantry_1000`, `velopark_gantry_1500`) and still (`_still`) for the layouts that do not start under them. |
| `vp_<layout>.glb` | A layout's own: its cones and distance boards, its starts, pit boxes and timing lines, the lines across the roads it does not take. |

The trees and the parked karts are the editor's models, placed by the track file.

## Building

The editor builds the track: its Build dialog (the games ticked, and whether to install each), or from the command line with no window, as `release.ps1` and the Release action do:

```
"Top Race Editor.exe" --build --project <this folder> --games ac,beamng,rf2 [--install] [--install-beamng] [--install-rf2] [--all]
```

(from the editor's project, `npm run build-track -- --project <this folder> ...`). Run it from bash or as `release.ps1` does: PowerShell does not wait for the editor's windowed program otherwise. It makes `track/models` from the sources, then:

- `build/ac/content/tracks/techspeed_velopark`, the Assetto Corsa track, packed as `build/dist/techspeed_velopark_ac.7z`;
- the BeamNG.drive level, packed as `build/dist/techspeed_velopark_beamng.zip`: the 1500's track with every layout's start, its time trials and AI races;
- `build/rf2/Locations/techspeed_velopark`, the rFactor 2 location, every layout of it, to copy into rFactor 2's `ModDev/Locations` (`--install-rf2` does) and try in Mod Mode: only where rFactor 2 is installed, as the editor needs its ModMgr (`RF2_FOLDER` names its folder, else it is looked for in Steam's libraries).

Only what changed since the last build is made again; `--all` makes everything again. `--install` copies the track into Assetto Corsa (the folder in `AC_TRACKS`), `--install-beamng` the level into BeamNG's mods (`BEAMNG_MODS`), `--install-rf2` the location into ModDev (`RF2_FOLDER`). The build reads only the sources, none of the tools.

To edit a model in Blender: File > Import > glTF 2.0 the `.glb`, then File > Export > glTF 2.0 over it, as glTF Binary, with Include > Custom Properties on and Images set to None. The build then puts back what Blender changes: names it made unique with `.001`, moved objects, missing tangents, textures it leaves out. Faces with no area are dropped. A new material without `kn5` properties becomes a plain `ksPerPixel` one with its base colour texture; copy the properties from another material to choose its shader.

## Tools

They read the Assetto Corsa build in `build/ac`, so build the track first. They need Python 3.13 and the packages in `tools/requirements.txt`:

```
py -3.13 -m venv .venv
.venv/Scripts/python -m pip install -r tools/requirements.txt
```

| Tool | What it does |
|---|---|
| `python tools/track_map.py` | Draws `docs/track_map.png` (see [Track map](#track-map)). |
| `python tools/objects_map.py` | Draws `docs/objects_map.png` (see [Objects map](#objects-map)). |
| `python tools/ground_covers.py` | Makes `source/textures/ground_covers.png` and the far photos' `far_*_covers.jpg`: the satellite picture with the tracks' grass (its `LAWNS`) as the onboard videos show it, the ground beside under what is paved, and the greens evened. Run it again when one of those or a paved area changes, then build. |
| `python tools/ac_map.py [layout ...]` | Draws the map Assetto Corsa shows in its track map app into `source/track/<layout>` (`map.png` and `data/map.ini`), from the layout's fast line and timing gates in `track.json`: the lap, its start line and its sectors' lines. Run it again for a layout when one of those changes, then build. It needs no build. |
| `python tools/techspeed_brand.py` | Draws Techspeed's brand as techspeedkart.com has it: the red T (the site's icon), TECHSPEED in its wordmark's face (Orbitron Black 1.3 times wide, the free match of the Eurostile Extended Black on the karts; the fonts and their licences in `tools/fonts/`) and the navy and red KART EQUIPMENT badge. It writes the track's logo and icon, `source/track/ui/logo.png` and `icon.png`, which the editor gives every game. The same file is in techspeed-kart and techspeed-taruma. |
| `python tools/social_preview.py <screenshot> [--x 0.5]` | Makes `docs/social_preview.jpg`, the repository's picture on GitHub (1280 by 640), from a screenshot of the track: cut to it, with the Techspeed badge and the track's name across its foot. |
| `python tools/pit_gable_signs.py` | Letters the four panels of the pit building's gables (the editor's `velopark_pit_gables`, laid on the pit building as `BUILDING_PIT_GABLES`): the track's own pictures of them in `source/textures/models` (`VpGable....png`), their words cut from `source/textures/OUT_pit_signs.png`. |
| `python tools/banner_picture.py` | Letters the cloth banner by the pit tent (the editor's `velopark_banner`, laid as `BANNER_PIT_TENT`): the track's own picture of its cloth, `source/textures/models/VpBanner.png`, red and black with TECHSPEED cut from `source/textures/OUT_pit_signs.png`. |
| `python tools/paver_picture.py ... ../techspeed-velopark`, in techspeed-farroupilha | Makes the grass pavers behind the kerbs, `source/textures/KerbPavers.png` and its bumps `KerbPavers_nm.png`, from a photo of real ones; the photo and the tool are there, as both tracks have the same pavers. |
| `python tools/tent_pad.py` | Makes the terrain's edit `tent_pad.npz`: the ground under the tent north of the pit building level out past the tent's north edge, where the platform (`paddock_platform.npz`) ended short of it; between the two pit lanes only, a grass bank down north of it. |
| `python tools/brand_textures.py` | Letters the start gantry board's ends with the brand (`source/textures/GantryBoard.png` and `GantryStill.png`). |
| `python tools/race_video.py` | Films the track's race video in Assetto Corsa and cuts it together: see [The race video](#the-race-video). |
| `node tools/readme_renders/render.mjs` | Renders `docs/renders` again (see [Renders](#renders)). |

`tools/kn5io.py` reads the build's kn5 models for the maps, and `tools/compass.py` turns the track's axes north up for them.

Until 0.8.5 the sources were made by about ninety Python tools, step by step: the ground levelled onto Google's heights, the track draped over it, the roads, kerbs, pavers and paint laid, the buildings, trees and replay cameras placed, the floor merged and checked for holes. The editor does all of that now, and they were taken out in 0.9.0, with their notes on how each part was made. They are in the history up to commit `edd501e`: `git show edd501e:CONTRIBUTING.md` has the whole account, `git show edd501e:tools/<name>.py` a tool.

## The race video

A video of about two minutes for the track's page: a grid of 10 karts racing from the afternoon into the night, filmed in
Assetto Corsa in 4K HDR at 60 frames per second, with the track's name and version over the start.
`python tools/race_video.py` makes all of it, in four steps that also run on their own (`plan`, `record`, `compose`, `check`):

- `video/race.toml` is what is the track's own: the kart and how many race, the words over the film, the hours, and where
  the cameras stand along the lap. `plan` draws them on the lap, `build/video/race/plan.png`.
- `record` films every shot in one race, with OBS (about 8 minutes: leave the computer alone), then draws a sheet of
  them, `build/video/race/takes/<take>.jpg`. `--only late,night` films just those again. It names any shot
  that was too much for the graphics card (a low sun over many trees): film that one again a step lower,
  `record --only dusk --dlss 0.5`.
- Look at the sheet. `build/video/race/edit.toml` says which take of each shot is used, and which part of it: change it
  where a kart comes late or a post is in the way, then run `compose` again.
- `check` prints the film's length, loudness and any repeated frames, and draws a sheet of it, `film.jpg`.

It needs the Techspeed Kart repository beside this one (`../techspeed-kart`, or `KART_REPO`: its tools drive OBS and the
game), the track and the kart installed in Assetto Corsa with Custom Shaders Patch, and OBS open with its WebSocket server
on and a scene showing the whole 4K HDR screen. The game's and OBS's settings are put back after. The version in the
film is the changelog's newest: film it after building and installing the release. The script is the same in every
Techspeed track and Guaporé Kartodrome: a change to it goes into all four.

## Linting and SonarQube

The tools' Python is linted with [Ruff](https://docs.astral.sh/ruff/), set up in `pyproject.toml` as in Techspeed Kart and Techspeed Tarumã: pyflakes, pycodestyle and bugbear (unused and shadowed names, repeated dict keys, mutable defaults, `zip()` always given `strict=`), with a few of pylint's checks as Ruff runs them: pylint's errors, `open()` in text mode always given `encoding=` (Windows otherwise writes its ANSI code page), `subprocess.run` always given `check=`, and names unpacked but unused marked with a leading `_`. Lines are 120 columns and may run to 140.

Ruff runs before every commit, and a commit with findings stops; set it up once per clone:

```
.venv/Scripts/python -m pip install -r tools/requirements-dev.txt
.venv/Scripts/pre-commit install    # the hook (.pre-commit-config.yaml), beside Git LFS's own
.venv/Scripts/ruff check            # by hand, any time; --fix for what it can mend itself
```

On GitHub it runs as the first job of the Release action: with findings, nothing is built or published. Ruff's version is pinned in three places that must agree: `tools/requirements-dev.txt`, `.pre-commit-config.yaml` and `docker-compose.yml`.

`docker-compose.yml` runs a [SonarQube](https://www.sonarsource.com/products/sonarqube/) Community Build on this machine (http://localhost:9002, with a Postgres for its data; port 9002 so it can run beside Techspeed Kart's on 9000 and Techspeed Tarumã's on 9001), for a deeper scan of the tools' Python, the README renders' JavaScript and TypeScript and the workflows, with Ruff's findings alongside SonarQube's own (`sonar-project.properties`):

```
docker compose up -d --wait           # the server (the first start takes a minute or two)
docker compose run --rm scanner       # Ruff's report into build/sonar, then the scan (about a minute)
docker compose down                   # stop it; the results stay in the volumes (down -v deletes them)
```

The scanner needs a token: log in as admin (admin the first time; it asks for a new password), create one under My Account, Security (Global Analysis Token), and put it in the `.env` file beside `docker-compose.yml` as `SONAR_TOKEN=<token>` (`.env` is ignored by Git). The scanner sees `tools/` and `.github/` only, `tools/reference` covered by an empty folder (gigabytes of data, not code), and not `.git`, so SonarQube shows no blame (`sonar.scm.disabled`).

## Making a release

Every release follows the rules in steps 1, 3 and 4; don't tag until they all hold.

1. **Consolidate the changelog.** The `## Unreleased` section at the top of [CHANGELOG.md](CHANGELOG.md) becomes `## <version>`, the version being released; the release stops without it, and the Release action uses it as the release notes. Only finished work goes in: what is half done or doesn't work yet goes back to `TODO.md`, not into the release notes. One line per change, written for the players, each said once (a fix to something new in the same release is not a line of its own). Each line short and plain, within 160 columns: what the players see or feel, not how it was made.
2. Run `.\release.ps1 -Version <version>`. It sets the version in the track's README, layout files and Custom Shaders Patch config in `source/track`, builds Assetto Corsa and BeamNG.drive from the sources with the editor, which packs `build\dist\techspeed_velopark_ac.7z` and `build\dist\techspeed_velopark_beamng.zip`. It finds the editor as `-Editor <path>` names it (its installed `Top Race Editor.exe`, or its project's folder, run with Node), else in `TOP_RACE_EDITOR`, else installed, else `..\top-race-editor`. Add `-Install` to copy the track into Assetto Corsa too, `-SkipBuild` to only set the version, or `-DryRun` to see what it would change.
3. **Bring every picture up to date** from that build, and look at each one: they must show the track as it ships. `node tools/readme_renders/render.mjs` renders `docs/renders`, `python tools/track_map.py` and `python tools/objects_map.py` draw the maps, and `python tools/techspeed_brand.py` writes the logos in `source/track/ui`; the layouts' previews and outlines come from the editor's build. The Assetto Corsa and BeamNG.drive screenshots in `docs/screens` are taken in the games with the new version installed, the same views in both, with HDR off in both (a screenshot of an HDR picture comes out burnt or pale); Assetto Corsa's night ones are brightened a little afterwards. `python tools/social_preview.py <screenshot>` makes `docs/social_preview.jpg` from one. Upload the new social preview to GitHub (Settings, Social preview) and the new screens to overtake.gg.
4. **Revise every document.** Read `README.md`, `CONTRIBUTING.md`, `TODO.md`, the track's own `source/track/README.md` and `overtake/OVERTAKE.md` (its `Version:` line too) through against the release and fix what is stale: layouts, features, figures, file names, install steps, known issues. A finished `TODO.md` item goes into the changelog.
5. Commit, then tag and push the tag:

   ```
   git tag v<version>
   git push origin main v<version>
   ```

The Release action lints the tools, then builds the two archives from the sources with a release of the editor (the workflow's `EDITOR_VERSION`, downloaded from its GitHub releases; raise it to build with a newer editor), on a Windows runner, and attaches them to a GitHub release, with the version's changelog section as its notes. It takes about half an hour. It runs on releases only, as Techspeed Kart's: the tag's commit must be on `main`, and nothing else is built (not a push to `main`, another branch or a run by hand). Download the AC 7z from the release and upload it to overtake.gg; the zip is the BeamNG.drive download. To bring rFactor 2 back, add `rf2` to the action's and `release.ps1`'s `--games` where rFactor 2 is installed, and pack `build/rf2/Locations` into `techspeed_velopark_rf2.7z` as 0.8.5's action did.

The archives are named as the Techspeed karts' are: the track's id, `techspeed_velopark`, which is also its Assetto Corsa folder, its BeamNG.drive level and its rFactor 2 location (and would be an Assetto Corsa EVO version's), then the game, with no version, in letters, digits and `_` only, as BeamNG.drive asks of mod zips. So a new version replaces the old one in the mods folder.
