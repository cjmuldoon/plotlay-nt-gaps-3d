# Fly through the West MacDonnell gaps

A line drawn on the map near Alice Springs, up the Todd River through Heavitree Gap, west along the foot of the Heavitree Range and north up Roe Creek through Simpsons Gap, then flown in [Plotlay](https://www.getplotlay.com)'s 3D view. The place is built with Any place in 3D's Landscape mode: the ground alone, 10 km round, with the aerial photo on it and no buildings. **Live version, with the video:** [getplotlay.com/showcase/nt-gaps-3d](https://www.getplotlay.com/showcase/nt-gaps-3d/)

| The route drawn on the map | Simpsons Gap |
|---|---|
| ![The drawn line from Heavitree Gap to Simpsons Gap](visuals/route_drawn.jpg) | ![The 3D view in Simpsons Gap](visuals/simpsons.jpg) |

**22.4 km drawn with the Line tool and flown 140 m up.** Building the landscape took 9.2 s on a Mac.

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=nt-gaps-3d&as=client)

## The gaps on 30 m heights

No LiDAR covers these ranges, so the heights are 30 m satellite data (SRTM, through AWS Terrain Tiles at zoom 14, the tiles Plotlay's 3D view used). Measured on them with `scripts/profile.py`: the floor is the lowest ground within 200 m of the gap, the depth is the lower of the two ridges on a 2 km west to east line through the floor, less the floor, and the width is taken at half that depth.

| Place | Floor, m | Depth, m | Width at half depth, m |
|---|---:|---:|---:|
| Heavitree Gap | 558 | 86 | 340 |
| Simpsons Gap | 609 | 83 | 260 |
| Standley Chasm | 758 | 62 | 310 |
| Ormiston Gorge | 665 | 158 | 440 |

Standley Chasm is a few metres wide; at 30 m it does not show, and its numbers above are the valley round it. That is why the flight leaves it out. Ormiston Gorge shows, but it is about 117 km west of Alice Springs, outside a 15 km place round the town.

## What's here

| File | What |
|---|---|
| [`data/route.geojson`](data/route.geojson) | The drawn line (22 points) and its two pins |
| [`data/gaps.json`](data/gaps.json) | The profiles above, the route length, the build time |
| [`scripts/profile.py`](scripts/profile.py) | Reads the terrain tiles and measures each gap (Python and Pillow) |
| [`visuals/`](visuals) | The route, frames from the flight, the place screen, the 3D view and the video (`gaps_1x1.mp4`) |

## Read it carefully

- 30 m satellite heights are a surface model and smooth anything narrower than about 30 m: walls read as slopes. The depths and widths are indicative.
- The route was drawn by hand from the mapped rivers and the ridge lines; it is a line to fly, not a walking track.
- The ranges are in Tjoritja / West MacDonnell National Park, Arrernte country.

## Make your own

Open [app.plotlay.io/?start=place](https://app.plotlay.io/?start=place), tick Landscape, pick a place and how far round (up to 15 km), build it. Draw a line with the Line tool and a pin at each end, then open 3D and press Fly along.
