# Elevation

The real ground's heights from Google's Elevation API, and where the track lies on the Earth. The editor's terrain
(`tools/reference/terrain/terrain.json`) reads them: the track's ground, and the far land round it, are made from these
heights with the tops of trees and buildings filtered out.

| File | What it is |
|---|---|
| `location.json` | Where the track lies: AC's x and z to latitude and longitude, fitted from the roads of `velopark.glb` to the kart track's raceways in OpenStreetMap. The track is turned 0.84° from north (x runs west, z north), and AC's origin is at -29.8224384, -51.3243365, 117.5 m south and 8.2 m west of the layouts' geotag. Every picture of the track from above, the editor's and `tools/compass.py`'s, turns it north up from this. |
| `google_<date>.json` | Google's heights on a 10 m grid over the track (x -260 to 300, z -140 to 380), each point's x, z, latitude, longitude, height and the resolution Google gives (9.54 m over the whole track). |
| `google_wide_<date>.json` | Google's heights every 20 m over the whole near ground (x -500 to 500, z -440 to 440). |
| `osm_property_<date>.json` | OpenStreetMap's buildings, roads, fences and water round the track, which the terrain's filters take out of the heights. |

Google's heights are matched to the track's by the roads' median, at an offset of 9.64 m (the terrain's `offset_m`):
the track's y + 9.64 is the height above sea level. They were fetched, and the track levelled onto them, by tools
taken out in 0.9.0; `git show edd501e:tools/reference/elevation/README.md` has how the track's ground compared with
them before and after.
