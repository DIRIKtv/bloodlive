"""Makes the Blood theme's fonts in assets/fonts from the files Blood's website uses.

python tools/fonts.py FOLDER    (needs fonttools and brotli)

FOLDER holds the .woff2 files of site/vendor/landing-base/public/fonts in github.com/anomalyco/blood.
Each result starts from the website's own letters and takes every other character from full OpenMono.
"""
import pathlib
import sys
import tempfile

from fontTools import subset
from fontTools.merge import Merger
from fontTools.ttLib import TTFont

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "fonts"
DROP = ["GSUB", "GPOS", "GDEF", "BASE", "STAT", "DSIG", "meta", "gasp", "cvt ", "fpgm", "prep"]


def build(name, style, weight, parts):
    seen, files = set(), []
    with tempfile.TemporaryDirectory() as tmp:
        for i, part in enumerate(parts):
            font = TTFont(src / f"{part}.woff2")
            # Private-use icons are not text.
            keep = {c for c in font.getBestCmap() if not 0xE000 <= c <= 0xF8FF and c < 0xF0000} - seen
            seen |= keep
            options = subset.Options(hinting=False, layout_features=[], notdef_outline=True, drop_tables=DROP, name_IDs=[0, 1, 2, 3, 4, 5, 6, 13, 14])
            cut = subset.Subsetter(options)
            cut.populate(unicodes=keep)
            cut.subset(font)
            font.flavor = None
            files.append(f"{tmp}/{i}.ttf")
            font.save(files[-1])
        font = Merger().merge(files) if len(files) > 1 else TTFont(files[0])
        if name == "OpenMono":
            for ident, text in ((1, f"BloodLive OpenMono {style}"), (2, "Regular"), (3, f"BloodLive-OpenMono-{style}"), (4, f"BloodLive OpenMono {style}"), (6, f"BloodLive-OpenMono-{style}")):
                font["name"].setName(text, ident, 3, 1, 0x409)
            font["OS/2"].usWeightClass = weight
        font.save(out / f"{name}-{style}.ttf")
        print(name, style, len(font.getBestCmap()), "characters")


build("OpenMono", "Regular", 400, ["openmono-kinky-400", "openmono-regular-latin", "openmono-regular-rest"])
build("OpenMono", "Medium", 500, ["openmono-brand-500", "openmono-regular-latin", "openmono-regular-rest"])
build("OpenMono", "Bold", 700, ["openmono-brand-700", "openmono-bold-latin", "openmono-bold-rest"])
build("Anton", "Regular", 400, ["anton"])
