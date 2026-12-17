from check import valid, Path
from tempfile import TemporaryDirectory
from shutil import copyfile
xml = Path("guide.mlt").read_text()
cases = [
    ("original", xml, True),
    ("wrong order", xml.replace('producer="p2"', 'producer="t"').replace('producer="p3"', 'producer="p2"').replace('producer="t"', 'producer="p3"'), False),
    ("three entries", xml.replace('<entry producer="p4" in="0" out="149"/>', ''), False),
    ("duplicate", xml.replace('producer="p2"', 'producer="p1"'), False),
    ("wrong resource", xml.replace("card1.png", "card4.png"), False),
    ("bad xml", xml[:-1], False),
]
def run(label, text, expected, folder):
    try:
        actual = valid(text, folder)
    except Exception as e:
        actual = type(e).__name__
    print(label, actual, "OK" if actual == expected else "FAIL")
for c in cases:
    run(*c, Path("."))
with TemporaryDirectory(dir=".") as name:
    folder = Path(name)
    for i in [1,2,3]:
        copyfile(f"card{i}.png",folder/f"card{i}.png")
    run("missing file",xml,False,folder)
    (folder/"card4.png").touch()
    run("empty file",xml,False,folder)
