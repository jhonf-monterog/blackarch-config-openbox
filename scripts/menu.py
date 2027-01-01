#!/usr/bin/env python3
"""Write the Openbox menu: the one of menu.xml, next to this script, with the BlackArch tools.

The tools come from the catalog of blackarch-packages-installer: a menu for each type, and
an entry for each tool that opens /opt/apps/TOOL/run.sh, which opens the tool or installs
it first.

Usage: menu.py [CATALOG] > menu.xml
"""
import collections
import os
import sys
from xml.sax.saxutils import escape, quoteattr

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu.xml")
APPS = "/opt/apps"
# the lines of menu.xml that the tools replace
MENUS = "<!-- the menus of the BlackArch tools, one for each type -->\n"
ENTRIES = "  <!-- and here they open -->\n"


def load_catalog(path):
    """{type: [(tool, its directory in /opt/apps)]}"""
    types = collections.defaultdict(list)
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                directory, tool, *_, kinds = line.split("\t")
                for kind in kinds.split():
                    types[kind].append((tool, directory))
    return types


def item(tool, directory):
    label = quoteattr(tool.replace("_", "__"))  # Openbox takes a single one as a shortcut
    command = escape(f"urxvt -title '{tool}' -e {APPS}/{directory}/run.sh --menu")
    return (f"  <item label={label}>\n"
            f'      <action name="Execute">\n'
            f"          <command>{command}</command>\n"
            f"      </action>\n"
            f"  </item>\n")


def main(catalog=f"{APPS}/.lib/catalog.tsv"):
    types = load_catalog(catalog)
    menus = [f'<menu id="blackarch-{kind}-menu" label="{kind}">\n'
             + "".join(item(*tool) for tool in sorted(types[kind], key=lambda t: (t[0].lower(), t)))
             + "</menu>\n" for kind in sorted(types)]
    entries = [f'  <menu id="blackarch-{kind}-menu"/>\n' for kind in sorted(types)]
    with open(TEMPLATE, encoding="utf-8") as f:
        template = f.read()
    for mark in (MENUS, ENTRIES):
        if mark not in template:
            sys.exit(f"{TEMPLATE} does not have the line: {mark.strip()}")
    sys.stdout.write(template.replace(MENUS, "\n".join(menus)).replace(ENTRIES, "".join(entries)))


if __name__ == "__main__":
    main(*sys.argv[1:])
