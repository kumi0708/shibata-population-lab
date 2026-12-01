"""Extract Shibata-only MLIT monthly human-flow data from official ZIP files."""
from __future__ import annotations

import csv
import io
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "public" / "data" / "flow.json"
CITY = "15206"


def nested_rows(outer_path: Path):
    with zipfile.ZipFile(outer_path) as outer:
        for name in sorted(n for n in outer.namelist() if n.endswith(".csv.zip")):
            with zipfile.ZipFile(io.BytesIO(outer.read(name))) as inner:
                csv_name = next(n for n in inner.namelist() if n.endswith(".csv"))
                with inner.open(csv_name) as raw:
                    text = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
                    yield from csv.DictReader(text)


def attributes():
    result = {}
    with zipfile.ZipFile(RAW / "attribute.zip") as outer:
        nested_name = next(n for n in outer.namelist() if "2020" in n and n.endswith(".csv.zip"))
        with zipfile.ZipFile(io.BytesIO(outer.read(nested_name))) as inner:
            csv_name = next(n for n in inner.namelist() if n.endswith(".csv"))
            with inner.open(csv_name) as raw:
                rows = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline=""))
                for row in rows:
                    if row["citycode"] == CITY:
                        result[row["mesh1kmid"]] = {
                            "id": row["mesh1kmid"],
                            "center": [float(row["lon_center"]), float(row["lat_center"])],
                            "bounds": [
                                [float(row["lon_min"]), float(row["lat_min"])],
                                [float(row["lon_max"]), float(row["lat_max"])],
                            ],
                        }
    return result


def main():
    meshes = attributes()
    observations = {}
    for row in nested_rows(RAW / "monthly_mdp_mesh1km_15.zip"):
        if row["citycode"] != CITY or row["mesh1kmid"] not in meshes:
            continue
        key = f'{row["year"]}-{int(row["month"]):02d}-{row["dayflag"]}-{row["timezone"]}'
        observations.setdefault(key, []).append([row["mesh1kmid"], int(row["population"])])

    origins = {}
    for row in nested_rows(RAW / "monthly_fromto_city_15.zip"):
        if row["citycode"] != CITY:
            continue
        key = f'{row["year"]}-{int(row["month"]):02d}-{row["dayflag"]}-{row["timezone"]}'
        bucket = origins.setdefault(key, [None, None, None, None])
        bucket[int(row["from_area"])] = int(row["population"])

    periods = sorted({"-".join(k.split("-")[:2]) for k in observations})
    payload = {
        "metadata": {
            "source": "国土交通省 全国の人流オープンデータ（1kmメッシュ、市区町村単位発地別）",
            "sourceUrl": "https://www.geospatial.jp/ckan/dataset/mlit-1km-fromto",
            "license": "政府標準利用規約",
            "cityCode": CITY,
            "period": "2019-01/2021-12",
            "missing": "10人未満等の非公表レコードは欠損。ゼロ補完しない",
            "dayFlags": {"0": "休日", "1": "平日", "2": "全日"},
            "timezones": {"0": "昼間（11-14時台）", "1": "深夜（1-4時台）", "2": "終日"},
            "originAreas": ["新発田市内", "新潟県内の他市町村", "同一地方ブロックの他県", "地方ブロック外"],
        },
        "periods": periods,
        "meshes": list(meshes.values()),
        "observations": observations,
        "origins": origins,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{OUT}: {len(meshes)} meshes, {len(observations)} observations, {len(origins)} origin rows")


if __name__ == "__main__":
    main()
