"""Measure the West MacDonnell gaps on 30 m heights: AWS Terrain Tiles (terrarium, zoom 14; SRTM courtesy of the USGS),
the tiles Plotlay's 3D view reads where no finer open terrain model covers a place. For each gap: the floor is the lowest
ground within 200 m of the given point; a 2 km west to east line through the floor; the depth is the lower of the two
ridges on it less the floor; the width is measured where the ground crosses half that depth.
  python3 profile.py [out.json]      (tiles are cached in ./dem)"""
import math, urllib.request, os, sys, json
from PIL import Image
Z = 14
os.makedirs('dem', exist_ok=True)
cache = {}
def tile(x, y):
    if (x, y) not in cache:
        f = f'dem/{Z}_{x}_{y}.png'
        if not os.path.exists(f):
            u = f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png'
            open(f, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'gap-profile'}), timeout=30).read())
        cache[(x, y)] = Image.open(f).convert('RGB')
    return cache[(x, y)]
def h(lat, lon):
    n = 2 ** Z * 256; x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    r, g, b = tile(int(x // 256), int(y // 256)).getpixel((int(x % 256), int(y % 256)))
    return r * 256 + g + b / 256 - 32768
G = {'Heavitree Gap': (-23.7255, 133.8657), 'Simpsons Gap': (-23.6745, 133.7195), 'Standley Chasm': (-23.7198, 133.4708), 'Ormiston Gorge': (-23.6255, 132.7290)}
out = {}
for name, (la, lo) in G.items():
    best = None
    for dy in range(-200, 201, 10):
        for dx in range(-200, 201, 10):
            L = la + dy / 111320; Q = lo + dx / (111320 * math.cos(math.radians(la))); v = h(L, Q)
            if best is None or v < best[0]: best = (v, L, Q)
    f, L, Q = best
    prof = [(s, h(L, Q + s / (111320 * math.cos(math.radians(L))))) for s in range(-1000, 1001, 10)]
    lw = max(prof[:100], key=lambda x: x[1]); rw = max(prof[101:], key=lambda x: x[1])
    depth = min(lw[1], rw[1]) - f; half = f + depth / 2
    a = b = 100
    while a > 0 and prof[a][1] < half: a -= 1
    while b < len(prof) - 1 and prof[b][1] < half: b += 1
    out[name] = {'floor_m': round(f), 'west_crest_m': round(lw[1]), 'east_crest_m': round(rw[1]), 'depth_m': round(depth), 'width_half_depth_m': prof[b][0] - prof[a][0], 'crest_to_crest_m': rw[0] - lw[0], 'at': [round(L, 5), round(Q, 5)]}
    print(name, out[name])
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), indent=1)
