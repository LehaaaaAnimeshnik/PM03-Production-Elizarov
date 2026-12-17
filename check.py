from pathlib import Path
import xml.etree.ElementTree as ET

def valid(xml, folder):
    root = ET.fromstring(xml)
    return len(root.findall("playlist/entry")) == 4
