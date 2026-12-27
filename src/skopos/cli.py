
import argparse, json, os, pathlib
from .radar import fetch, report
def main(argv=None):
    p=argparse.ArgumentParser(prog="skopos",description="Essentia Skopos Radar")
    p.add_argument("--days",type=int,default=60); p.add_argument("--limit",type=int,default=30)
    p.add_argument("--out",default="reports/latest.md"); p.add_argument("--json",default="data/latest.json")
    a=p.parse_args(argv); data=fetch(a.days,a.limit,os.environ.get("GITHUB_TOKEN"))
    for path,content in [(a.out,report(data)),(a.json,json.dumps(data,ensure_ascii=False,indent=2))]:
        f=pathlib.Path(path); f.parent.mkdir(parents=True,exist_ok=True); f.write_text(content,encoding="utf-8")
    print(f"Scanned {len(data['items'])} repositories; report: {a.out}")
    return 0
