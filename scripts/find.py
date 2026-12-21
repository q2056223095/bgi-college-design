"""Search local reference data only. Python 3, no dependency."""
from pathlib import Path
import csv, argparse,sys
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('terms',nargs='*',help='关键词，多个词按匹配数排序')
p.add_argument('--style',type=str.upper,choices=list('ABCDEFGHIJKL'))
p.add_argument('--id',type=int,nargs='+')
p.add_argument('--limit',type=int,default=8)
args=p.parse_args()
def score(row):
    text=' '.join(row[2:6]).casefold()
    return sum(t.casefold() in text for t in args.terms)
with (base/'references/cases.tsv').open(encoding='utf8') as f:
    rows=list(csv.reader(f,delimiter='\t'))[1:]
hits=[r for r in rows if (not args.style or args.style==r[1]) and (not args.id or int(r[0]) in args.id) and (not args.terms or score(r))]
for r in sorted(hits,key=lambda row:(score(row),row[6]!='-'),reverse=True)[:max(args.limit,1)]:
    loc='仅索引' if r[6]=='-' else f'assets/{r[6]}.webp 第{r[7]}行第{r[8]}列'
    print(f'#{r[0]} {r[1]} {r[3]}  {r[4]}  {loc}\n  {r[5]}')
print(f'匹配 {len(hits)} 条')
