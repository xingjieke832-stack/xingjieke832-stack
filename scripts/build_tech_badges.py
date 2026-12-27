"""Generate standalone colored SVG badges with brand and engineering icons."""

import argparse
from html import escape
from pathlib import Path
from xml.etree import ElementTree


ICONS = {
    "chip": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 1v4m6-4v4M9 19v4m6-4v4M1 9h4m-4 6h4m14-6h4m-4 6h4"/>',
    "layers": '<path d="m2 7 10-5 10 5-10 5-10-5Zm0 5 10 5 10-5M2 17l10 5 10-5"/>',
    "drone": '<path d="m7 7 3 3m7-3-3 3m-7 7 3-3m7 3-3-3"/><circle cx="5" cy="5" r="4"/><circle cx="19" cy="5" r="4"/><circle cx="5" cy="19" r="4"/><circle cx="19" cy="19" r="4"/><rect x="9" y="9" width="6" height="6" rx="1"/>',
    "camera": '<rect x="2" y="6" width="20" height="15" rx="3"/><path d="m7 6 2-3h6l2 3"/><circle cx="12" cy="13.5" r="4"/>',
    "path": '<circle cx="4" cy="19" r="2"/><circle cx="20" cy="5" r="2"/><path d="M6 19h6a4 4 0 0 0 0-8H9a3 3 0 0 1 0-6h9"/>',
    "radar": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="5"/><path d="M12 12 19 5M12 2v20M2 12h20"/>',
    "box": '<path d="M8 3H3v5m13-5h5v5m0 8v5h-5M8 21H3v-5"/><rect x="7" y="7" width="10" height="10" rx="1"/>',
    "chart": '<path d="M3 3v18h18M6 16l5-6 4 3 6-8"/><circle cx="11" cy="10" r="1.3"/><circle cx="15" cy="13" r="1.3"/>',
    "grid": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/>',
    "terminal": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m5 9 4 3-4 3m7 1h6"/>',
    "hash": '<path d="m10 3-4 18m12-18-4 18M3 9h18M2 15h18"/>',
    "person": '<circle cx="12" cy="5" r="3"/><path d="M3 21v-3a6 6 0 0 1 6-6h6a6 6 0 0 1 6 6v3M8 14v7m8-7v7"/>',
}

# file stem, label, color, icon; a leading @ means a Simple Icons asset.
BADGES = [
    ("fm9g4b-v", "FM9G4B-V", "185B70", "chip"),
    ("pytorch", "PyTorch", "B83C27", "@pytorch"),
    ("transformers", "Transformers", "9B6509", "@huggingface"),
    ("peft", "PEFT", "6845A0", "layers"),
    ("lora", "LoRA", "355AA2", "layers"),
    ("bf16", "BF16", "287888", "chip"),
    ("cuda", "CUDA", "4C690B", "@nvidia"),
    ("python", "Python", "28649A", "@python"),
    ("pillow", "Pillow", "7850A0", "camera"),
    ("json", "JSON", "414D5D", "@json"),
    ("bounding-box", "Bounding Box", "1D6983", "box"),
    ("iou", "IoU / IoU50", "167E73", "chart"),
    ("sha256", "SHA-256", "365879", "hash"),
    ("ros1", "ROS1 Noetic", "22314E", "@ros"),
    ("px4", "PX4", "365B87", "drone"),
    ("mavros", "MAVROS", "3C6680", "radar"),
    ("realsense", "RealSense D435", "175A94", "camera"),
    ("vins-fusion", "VINS-Fusion", "08786F", "radar"),
    ("ego-planner", "EGO-Planner", "6853A1", "path"),
    ("fast-lio", "FAST-LIO", "176B6A", "radar"),
    ("occupancy-grid", "Occupancy Grid", "235D77", "grid"),
    ("ubuntu", "Ubuntu", "B4491A", "@ubuntu"),
    ("git", "Git", "B73C30", "@git"),
    ("bash", "Bash", "315C47", "terminal"),
    ("ros2", "ROS2 Jazzy", "384A75", "@ros"),
    ("orb-slam3", "ORB-SLAM3", "5D49A0", "radar"),
    ("navigation", "Autonomous Navigation", "166A75", "path"),
    ("avoidance", "Obstacle Avoidance", "9A6214", "path"),
    ("following", "Person Following", "4D677F", "person"),
    ("quantization", "Int4 / NF4", "694F88", "chip"),
]


def build_badge(label, color, icon, icons_dir):
    width = max(72, 52 + int(len(label) * 7.8))
    if icon.startswith("@"):
        source = ElementTree.parse(icons_dir / f"{icon[1:]}.svg")
        paths = source.findall("{http://www.w3.org/2000/svg}path")
        markup = "".join(f'<path d="{escape(path.attrib["d"], quote=True)}"/>' for path in paths)
        icon_svg = f'<g transform="translate(9 7) scale(.75)" fill="#fff">{markup}</g>'
    else:
        icon_svg = f'<g transform="translate(9 7) scale(.75)" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="32" viewBox="0 0 {width} 32" role="img" aria-label="{escape(label, quote=True)}">
<title>{escape(label)}</title><rect width="{width}" height="32" rx="7" fill="#{color}"/><rect x="1" y="1" width="{width - 2}" height="30" rx="6" fill="none" stroke="#fff" stroke-opacity=".15"/>
{icon_svg}<path d="M34 7v18" stroke="#fff" stroke-opacity=".25"/><text x="42" y="20.5" font-family="Arial, Helvetica, sans-serif" font-size="13" font-weight="700" fill="#fff">{escape(label)}</text></svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--icons-dir", type=Path, required=True, help="Simple Icons package icons directory")
    parser.add_argument("--output", type=Path, default=Path("assets/badges"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for filename, label, color, icon in BADGES:
        (args.output / f"{filename}.svg").write_text(build_badge(label, color, icon, args.icons_dir), encoding="utf-8")


if __name__ == "__main__":
    main()
