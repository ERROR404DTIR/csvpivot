#!/usr/bin/env python3
"""Create pivot summaries from CSV files using only the Python standard library."""
import argparse,csv,sys
from collections import defaultdict
from pathlib import Path

AGGS={"count","sum","avg","min","max"}

def pivot(path,groups,value=None,agg="count"):
 if agg not in AGGS: raise ValueError(f"aggregation must be one of {sorted(AGGS)}")
 groups=[x.strip() for x in groups if x.strip()]
 if not groups: raise ValueError("at least one grouping column is required")
 buckets=defaultdict(list)
 with Path(path).open(newline="",encoding="utf-8-sig") as f:
  reader=csv.DictReader(f)
  if not reader.fieldnames: raise ValueError("CSV has no header")
  required=set(groups+([value] if value else [])); missing=required-set(reader.fieldnames)
  if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
  for line,row in enumerate(reader,2):
   key=tuple((row.get(k) or "").strip() for k in groups)
   if agg=="count": buckets[key].append(1)
   else:
    try: number=float(row[value])
    except (TypeError,ValueError): raise ValueError(f"line {line}: {value} must be numeric")
    buckets[key].append(number)
 result=[]
 for key,values in sorted(buckets.items()):
  if agg=="count": total=len(values)
  elif agg=="sum": total=sum(values)
  elif agg=="avg": total=sum(values)/len(values)
  elif agg=="min": total=min(values)
  else: total=max(values)
  result.append((*key,total))
 return result

def write_csv(rows,groups,agg,path):
 with Path(path).open("w",newline="",encoding="utf-8") as f:
  w=csv.writer(f); w.writerow(list(groups)+[agg]); w.writerows(rows)

def self_test():
 import tempfile
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/"in.csv"; p.write_text("region,amount\nnorth,10\nnorth,20\nsouth,5\n",encoding="utf-8")
  assert pivot(p,["region"],"amount","sum")==[("north",30.0),("south",5.0)]
  assert pivot(p,["region"],None,"count")==[("north",2),("south",1)]
  try: pivot(p,["missing"],"amount","sum")
  except ValueError: pass
  else: raise AssertionError("missing column accepted")
 print("CSVPivot self-test: OK")

def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--self-test",action="store_true"); p.add_argument("file",nargs="?"); p.add_argument("--group",default=""); p.add_argument("--value"); p.add_argument("--agg",choices=sorted(AGGS),default="count"); p.add_argument("--output",default="pivot.csv"); x=p.parse_args()
 if x.self_test: self_test(); return 0
 if not x.file: p.print_help(); return 2
 try:
  groups=[g for g in x.group.split(",") if g]; result=pivot(x.file,groups,x.value,x.agg); write_csv(result,groups,x.agg,x.output); print(f"wrote {len(result)} groups to {x.output}"); return 0
 except (OSError,ValueError) as exc: print(f"error: {exc}",file=sys.stderr); return 1
if __name__=="__main__": raise SystemExit(main())
