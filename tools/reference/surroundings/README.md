# Surroundings

What lies round the track, 3 km by 3 km (AC's x and z from -1500 to 1500, round the origin), and the far land out to 16 km, as the editor's terrain (`../terrain/terrain.json`) reads them: its satellite picture, heights and buildings, and its `far`. None of it ships: the far land past the map is painted from `far_middle_covers.jpg` and `far_outer_covers.jpg` below, and only what the build paints ships. The 3 km files were fetched by a tool taken out in 0.9.0 (`git show edd501e:tools/surroundings.py`).

| File | What it is |
|---|---|
| `surroundings.jpg`, `.json` | Google's satellite pictures (zoom 17 at scale 2, about half a metre a pixel, laid at a metre a pixel), over x from -1500 to 1800 (as far west as the far ground reaches) and z from -1500 to 1500, north up, x falling to the right as the ground photo is, over the track's ground photo, which shows only in the middle where no picture was fetched. The `.json` says where each pixel lies. |
| `google_heights_<date>.json` | Google's heights every 20 m over the 3 km, but where `../elevation/google_*.json` and `google_wide_*.json` already have them. Same columns as those. |
| `osm_<date>.json` | OpenStreetMap's roads, buildings, land use, woods and water over the 3 km. The area is sparsely mapped: 145 roads and tracks, 20 buildings, 3 natural areas. |
| `far_heights_30m.json`, `far_heights_100m.json` | The far land's heights (the terrain's `far`), from AWS Terrain Tiles: every 30 m out to 4 km and every 100 m out to 16.5 km, but where a finer file has them, moved down 1.67 m to Google's heights here. Made by the editor's `scripts/far-land.mjs`. |
| `far_middle.jpg`, `far_outer.jpg`, `.json` | The far land's pictures, Esri World Imagery as it was on 28 March 2024 (Wayback release 13968: today's shows the May 2024 flood): 2 m a pixel out to 4 km, 8 m a pixel out to 16 km. Only what the build paints from them ships (`source/textures/FarGround*.jpg`), and it reads their `far_*_covers.jpg` (`tools/ground_covers.py`): the same with the greens as the near ground's. Made by the same script. |
