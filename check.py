from pathlib import Path
import xml.etree.ElementTree as ET

def valid(xml, folder):
    try:
        root = ET.fromstring(xml)
        refs = {}
        for item in root.findall("producer"):
            key = item.attrib["id"]
            if key in refs:
                return False
            refs[key] = item.findtext("property[@name='resource']")
        names = [refs[x.attrib["producer"]]
                 for x in root.findall("playlist/entry")]
        expected = [f"card{i}.png" for i in range(1, 5)]
        if names != expected:
            return False
        for name in names:
            path = folder / name
            if not path.is_file() or path.stat().st_size == 0:
                return False
        return True
    except (ET.ParseError, KeyError, OSError):
        return False
