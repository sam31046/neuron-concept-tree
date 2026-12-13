"""Render group-level NeurFlow results using the Graphviz dot executable."""

import json
import subprocess
import textwrap
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT_FOLDERS = [HERE / "group_summaries" / name for name in (
    "L5G1_L4G1_L4G3_json", "L4G1_L3G0_L3G1_json", "L4G3_L3G0_L3G2_json",
)]


def read_summary(folder, name):
    return json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))


def build_dot(folders):
    """Match the original notebook's folder order when a group occurs twice."""
    nodes = {}
    edges = {}
    for folder in folders:
        folder = Path(folder)
        nodes.update(read_summary(folder, "group_metadata"))
        weights = read_summary(folder, "feature_weights")
        evolution = read_summary(folder, "feature_evolution")
        for parent, children in read_summary(folder, "group_hierarchy").items():
            for child in children:
                edges[child, parent] = (weights[parent][child], evolution[parent][child])

    def quote(text):
        return json.dumps(str(text), ensure_ascii=False)

    lines = [
        'digraph Concepts {',
        'graph [rankdir=LR, bgcolor="white", pad=0.36, ranksep=0.78, nodesep=0.4,'
        ' labelloc=t, labeljust=l, fontname="Arial Bold", fontsize=22, fontcolor="#18344A",'
        ' label="Neuron group hierarchy\\n "];',
        'node [shape=box, style="rounded,filled", color="#94ADB8", fillcolor="#EDF4F6",'
        ' fontname=Arial, fontsize=12, fontcolor="#18344A", margin="0.22,0.16"];',
        'edge [fontname="Arial Bold", fontsize=11, fontcolor="#25566B", color="#537887", arrowsize=0.72];',
    ]
    for group, info in nodes.items():
        title = f"{group}  |  Feature map {info['feature_map_id']}"
        label = "\n".join([title, ""] + textwrap.wrap(info["description"], width=31))
        lines.append(f"{quote(group)} [label={quote(label)}];")
    for (child, parent), (weight, description) in edges.items():
        lines.append(f"{quote(child)} -> {quote(parent)} "
                     f"[label={quote(f'{weight:.2f}')}, tooltip={quote(description)}];")
    return "\n".join(lines + ["}"])


def render(folders=DEFAULT_FOLDERS, destination=HERE.parent / "docs" / "concept_tree.svg"):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["dot", "-Tsvg", "-o", str(destination)], input=build_dot(folders),
                   encoding="utf-8", check=True)
    return destination


if __name__ == "__main__":
    print(render())
