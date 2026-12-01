"""Extract Shibata's 250 m future-population meshes from the official MLIT ZIP."""
from __future__ import annotations

import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "250m_mesh_2024_15_GEOJSON.zip"
OUTPUT = ROOT / "public" / "data" / "projection.geojson"
YEARS = (2020, 2025, 2030, 2035, 2040, 2045, 2050, 2055, 2060, 2065, 2070)


def main():
    with zipfile.ZipFile(SOURCE) as archive:
        name = next(item for item in archive.namelist() if item.lower().endswith(('.geojson', '.json')))
        with archive.open(name) as source:
            collection = json.load(source)

    features = []
    for feature in collection["features"]:
        props = feature["properties"]
        if str(props.get("SHICODE")) != "15206":
            continue
        features.append({
            "type": "Feature",
            "geometry": feature["geometry"],
            "properties": {
                "mesh": str(props["MESH_ID"]),
                "city": "15206",
                **{f"p{year}": props.get(f"PTN_{year}") for year in YEARS},
            },
        })
    OUTPUT.write_text(json.dumps({"type": "FeatureCollection", "features": features}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{OUTPUT}: {len(features)} features")


if __name__ == "__main__":
    main()
