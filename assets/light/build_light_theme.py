from pathlib import Path

DARK_DIR = Path("assets/dark")
LIGHT_DIR = Path("assets/light")

# Calibrated Dark Obsidian -> Technical Publication Light token map
TOKEN_MAP = {
    "#090B10": "#F6F8FB",  # Deep Obsidian      -> Alabaster Titanium
    "#121722": "#FFFFFF",  # Midnight Graphite  -> Archival Paper
    "#161D2B": "#F0F4F9",  # Elevated Graphite  -> Soft Paper Tint
    "#151C2B": "#E6ECF4",  # Blueprint Grid     -> Fine Drafting Grid
    "#222C40": "#CFD8E6",  # Panel Border       -> Crisp Steel Border
    "#2E3B54": "#B8C5D9",  # Signal Wire Base   -> Muted Blueprint Wire
    "#E8EDF5": "#0D111A",  # Soft Titanium      -> Deep Carbon Ink
    "#8993A7": "#525E75",  # Muted Steel        -> Slate Steel
    "#5B657A": "#748199",  # Micro Metadata     -> Quiet Technical Gray
    "#72F5C4": "#0D8A62",  # Aurora Mint        -> Deep Aurora Jade
    "#8B8CFF": "#4D4EE6",  # Electric Iris      -> Precision Iris
    "#FFCB8E": "#B86A14",  # Soft Amber         -> Burnished Amber
}


def build_light_svgs() -> None:
    LIGHT_DIR.mkdir(parents=True, exist_ok=True)
    svg_files = sorted(DARK_DIR.glob("*.svg"))
    if not svg_files:
        raise SystemExit("No SVG files found in assets/dark/")

    for src in svg_files:
        content = src.read_text(encoding="utf-8")
        for dark_hex, light_hex in TOKEN_MAP.items():
            content = content.replace(dark_hex, light_hex)
            content = content.replace(dark_hex.lower(), light_hex)
        dst = LIGHT_DIR / src.name
        dst.write_text(content, encoding="utf-8")
        print(f"Built {dst}")


if __name__ == "__main__":
    build_light_svgs()
