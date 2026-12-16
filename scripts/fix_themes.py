"""Set the Office theme colours of the deck and workbook to the study palette
(navy and greys) and use Times New Roman in the Excel charts.
Usage: python fix_themes.py file.pptx|file.xlsx [...]  (files are rewritten in place)"""
import sys, re, zipfile, shutil, os
PAL = {"accent1": "1B365D", "accent2": "5B7FA6", "accent3": "9FB3C8", "accent4": "7F7F7F",
       "accent5": "A6A6A6", "accent6": "333333", "dk2": "1B365D", "lt2": "F2F4F7",
       "hlink": "1B365D", "folHlink": "5B7FA6"}
def fix_theme(xml):
    for k, v in PAL.items():
        xml = re.sub(rf'(<a:{k}>\s*)<a:(?:srgbClr|sysClr)[^/]*/>', rf'\1<a:srgbClr val="{v}"/>', xml)
    return xml
for f in sys.argv[1:]:
    tmp = f + ".tmp"
    with zipfile.ZipFile(f) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if re.search(r'theme/theme\d+\.xml$', item.filename):
                data = fix_theme(data.decode("utf8")).encode("utf8")
            elif re.search(r'xl/charts/chart\d+\.xml$', item.filename):
                data = data.decode("utf8").replace('typeface="Arial"', 'typeface="Times New Roman"').encode("utf8")
            zout.writestr(item, data)
    shutil.move(tmp, f); print("fixed", f)
