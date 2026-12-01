import csv, json, pathlib
for path in pathlib.Path('public/data').glob('*.csv'):
    try: raw=path.read_bytes(); raw.decode('utf-8-sig'); enc='utf-8-sig'
    except UnicodeDecodeError: enc='cp932'
    with path.open(encoding=enc, newline='') as f:
        rows=list(csv.DictReader(f)); assert rows
        checked=[r for r in rows if r['合計'].isdigit() and r['男'].isdigit() and r['女'].isdigit() and int(r['合計'])>0]
        assert all(int(r['合計']) == int(r['男']) + int(r['女']) for r in checked)
    print(path, len(rows), 'records: OK')

flow = json.loads(pathlib.Path('public/data/flow.json').read_text(encoding='utf-8'))
assert flow['periods'][0] == '2019-01' and flow['periods'][-1] == '2021-12'
assert len(flow['meshes']) == 526 and len(flow['observations']) == 324
assert all(138 < mesh['center'][0] < 141 and 36 < mesh['center'][1] < 39 for mesh in flow['meshes'])
assert all(value >= 10 for rows in flow['observations'].values() for _, value in rows)
print('public/data/flow.json', len(flow['meshes']), 'meshes: OK')

projection = json.loads(pathlib.Path('public/data/projection.geojson').read_text(encoding='utf-8'))
assert projection['type'] == 'FeatureCollection' and len(projection['features']) == 1406
for feature in projection['features']:
    assert feature['properties']['city'] == '15206'
    assert all(138 < point[0] < 141 and 36 < point[1] < 39 for point in feature['geometry']['coordinates'][0])
    assert all(float(feature['properties'][f'p{year}'] or 0) >= 0 for year in range(2020, 2071, 5))
print('public/data/projection.geojson', len(projection['features']), 'features: OK')
