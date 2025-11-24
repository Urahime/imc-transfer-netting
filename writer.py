"""Write resulting transfers to XML in the expected schema."""
from pathlib import Path
from typing import Iterable
import xml.etree.ElementTree as ET


def write_xml(transfers: Iterable, dest: Path) -> None:
    root = ET.Element("Trsfs")
    for t in transfers:
        tr = ET.SubElement(root, "Trsf")
        ET.SubElement(tr, "PrdId").text = t.product
        ET.SubElement(tr, "AccFrom").text = t.acc_from
        ET.SubElement(tr, "AccTo").text = t.acc_to
        ET.SubElement(tr, "Qty").text = format(t.qty, "f")
        ET.SubElement(tr, "TrsfId").text = t.trsf_id
    ET.ElementTree(root).write(dest, encoding="utf-8", xml_declaration=True)