"""Draw docs/demo.gif from a real LawFinder run (needs pillow)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from lawfinder import find_laws

data = np.loadtxt("examples/kepler.csv", delimiter=",", skiprows=1)
laws = find_laws(data[:, :1], data[:, 1], ["distance"], tol=2e-3)

font = ImageFont.load_default(size=22)
lines = [("$ lawfinder kepler.csv --tol 2e-3", "#e6e9f5"),
         ("8 planets: distance -> period", "#9aa3c7")]
lines += [(f"size {x.size}   error {x.error:.1e}   {x}", "#e6e9f5") for x in laws]
lines[-1] = (lines[-1][0], "#43d39e")
lines.append(("Kepler's third law, found from the data.", "#43d39e"))

frames = []
for n in range(1, len(lines) + 1):
    im = Image.new("RGB", (900, 70 + 42 * len(lines)), "#0b1020")
    d = ImageDraw.Draw(im)
    for i, (text, color) in enumerate(lines[:n]):
        d.text((30, 35 + 42 * i), text, font=font, fill=color)
    frames.append(im)
frames[0].save("docs/demo.gif", save_all=True, append_images=frames[1:],
               duration=[900] * (len(frames) - 1) + [3500], loop=0)
