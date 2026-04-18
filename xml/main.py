import xml.etree.ElementTree as ET

tree = ET.parse("students.xml")
root = tree.getroot()

for s in root.findall("student"):
    name = s.find("name").text
    mark = s.find("mark").text
    print(name, mark)