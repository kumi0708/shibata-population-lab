import csv, pathlib
for path in pathlib.Path('public/data').glob('*.csv'):
    try: raw=path.read_bytes(); raw.decode('utf-8-sig'); enc='utf-8-sig'
    except UnicodeDecodeError: enc='cp932'
    with path.open(encoding=enc, newline='') as f:
        rows=list(csv.DictReader(f)); assert rows
        checked=[r for r in rows if r['合計'].isdigit() and r['男'].isdigit() and r['女'].isdigit() and int(r['合計'])>0]
        assert all(int(r['合計']) == int(r['男']) + int(r['女']) for r in checked)
    print(path, len(rows), 'records: OK')
