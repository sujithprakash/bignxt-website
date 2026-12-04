"""Builds the dotted world map (equirectangular) used in "The BIG Education Group" section.
Land mask comes from the world raster shipped with datashader's tests; run once, output is committed."""
import sys
from PIL import Image
SRC = sys.argv[1]
im = Image.open(SRC).convert('RGB')
W, H = im.size  # 512 x 256, lon -180..180, lat 90..-90
STEP = 4
LAT_MIN = -58  # leave out Antarctica
# BIG Education locations (from the designer's map): name, lat, lon, label side
PLACES = [('USA', 39, -98, 'l'), ('United Kingdom', 54, -2, 'l'), ('Kuwait', 29.3, 47.9, 'r'), ('Qatar', 25.3, 51.2, 'r'),
          ('UAE', 24.4, 54.4, 'r'), ('Oman', 21, 57, 'r'), ('Saudi Arabia', 24, 45, 'l'), ('India', 21, 78, 'r'), ('Australia', -25, 134, 'r')]
def land(x, y):
    r, g, b = im.getpixel((x, y))
    return not (b > r + 25 and b > g - 5) and not (r > 225 and g > 225 and b > 225 and y < 30)
ymax = int((90 - LAT_MIN) / 180 * H)
dots = []
for y in range(STEP // 2, ymax, STEP):
    for x in range(STEP // 2, W, STEP):
        if land(x, y): dots.append((x, y))
def xy(lat, lon): return ((lon + 180) / 360 * W, (90 - lat) / 180 * H)
svg = [f'<svg class="map" viewBox="0 0 {W} {ymax}" role="img" aria-label="World map marking BIG Education locations: ' + ', '.join(p[0] for p in PLACES) + '">']
svg.append('<g class="land">' + ''.join(f'<circle cx="{x}" cy="{y}" r="1.35"/>' for x, y in dots) + '</g>')
for n, lat, lon, side in PLACES:
    x, y = xy(lat, lon)
    tx = x + 7 if side == 'r' else x - 7
    svg.append(f'<g class="pin"><circle cx="{x:.1f}" cy="{y:.1f}" r="9" class="halo"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4.4"/></g>')
open(sys.argv[2], 'w', encoding='utf8').write(''.join(svg) + '</svg>')
print(len(dots), 'dots')
