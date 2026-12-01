export type ResidentRow = {
  date: string;
  code: string;
  name: string;
  secret: string;
  households: number;
  male: number;
  female: number;
  total: number;
};

export function parseResidents(text: string): ResidentRow[] {
  return text
    .trim()
    .split(/\r?\n/)
    .slice(1)
    .map((line) => {
      const p = line.split(',').map((value) => value.replace(/^"|"$/g, ''));
      return {
        date: p[0] ?? '',
        code: p[1] ?? '',
        name: p[2] ?? '',
        secret: p[3] ?? '',
        households: Number(p[4]) || 0,
        male: Number(p[5]) || 0,
        female: Number(p[6]) || 0,
        total: Number(p[7]) || 0,
      };
    });
}

export function sumResidents(rows: ResidentRow[]) {
  return rows.reduce(
    (sum, row) => ({
      total: sum.total + row.total,
      households: sum.households + row.households,
      male: sum.male + row.male,
      female: sum.female + row.female,
    }),
    {total: 0, households: 0, male: 0, female: 0},
  );
}

export function populationChange(current: number, base: number) {
  return {value: current - base, rate: base === 0 ? null : ((current - base) / base) * 100};
}

export function periodOrder(label: string) {
  const match = label.match(/令和(\d+)年(\d+)月/);
  return match ? (2018 + Number(match[1])) * 100 + Number(match[2]) : 0;
}

export function csvText(rows: (string | number | null)[][]) {
  return `\uFEFF${rows
    .map((row) => row.map((value) => `"${String(value ?? '').replaceAll('"', '""')}"`).join(','))
    .join('\r\n')}`;
}
