
"""Discover and classify newly created AI repositories on GitHub.

Standard library only. Data comes from the public GitHub Search API.
"""
from __future__ import annotations
import json, math, urllib.parse, urllib.request
from datetime import date, timedelta

CATEGORIES = [
 ("agents", "وكلاء الذكاء الاصطناعي", "AI Agents", ("agent","autonomous","crew","swarm","assistant")),
 ("models", "النماذج والتدريب", "Models & Training", ("model","llm","gpt","training","inference","transformer","fine-tun")),
 ("creative", "الإبداع والوسائط", "Creative & Media", ("image","video","audio","music","diffusion","generation","3d","terrain")),
 ("developer", "أدوات المطورين", "Developer Tools", ("developer","code","coding","api","sdk","framework","tool","serving","rag")),
 ("learning", "التعلم والمعرفة", "Learning & Knowledge", ("learn","course","tutorial","education","knowledge","path")),
]
EXPLAIN = {
 "agents": ("أداة وكلاء ذكاء اصطناعي تنفذ مهام متعددة الخطوات.", "An AI agent tool that carries out multi-step tasks.", "المطورون والفرق التي تؤتمت العمل.", "Developers and teams automating work."),
 "models": ("مشروع لبناء أو تدريب أو تشغيل نماذج ذكاء اصطناعي.", "A project for building, training, or running AI models.", "الباحثون ومهندسو الذكاء الاصطناعي.", "Researchers and AI engineers."),
 "creative": ("أداة إبداعية تولد أو تعالج الصور أو الصوت أو الفيديو أو العوالم.", "A creative tool generating or processing images, audio, video, or worlds.", "المصممون وصناع المحتوى والألعاب.", "Designers, creators, and game studios."),
 "developer": ("أداة تساعد المطورين على بناء أو نشر تطبيقات الذكاء الاصطناعي.", "A tool helping developers build or deploy AI applications.", "المطورون ومهندسو البرمجيات.", "Developers and software engineers."),
 "learning": ("مورد تعليمي لفهم الذكاء الاصطناعي وتطبيقه.", "A learning resource for understanding and applying AI.", "الطلاب والمطورون.", "Students and developers."),
 "other": ("مشروع ذكاء اصطناعي جديد يستحق المتابعة والتحقق.", "A new AI project worth watching and verifying.", "المهتمون بالذكاء الاصطناعي.", "AI enthusiasts."),
}
def classify(text):
    t=(text or "").lower()
    best=("other","أخرى","Other",0)
    for key,ar,en,words in CATEGORIES:
        n=sum(w in t for w in words)
        if n>best[3]: best=(key,ar,en,n)
    return best[:3]
def score(repo, today=None):
    today=today or date.today()
    created=date.fromisoformat(repo["created_at"][:10]); age=max(1,(today-created).days)
    stars=repo.get("stargazers_count",0); velocity=stars/age
    lic=(repo.get("license") or {}).get("spdx_id") or "NOASSERTION"
    desc=repo.get("description") or ""
    value=min(45, math.log10(stars+1)*18)+min(30, velocity*1.2)
    value+=15 if lic not in ("NOASSERTION","NONE") else 0
    value+=10 if len(desc)>=40 else 4 if desc else 0
    flags=[]
    if lic in ("NOASSERTION","NONE"): flags.append("رخصة غير مؤكدة / license unverified")
    if velocity>40: flags.append("نمو سريع جداً — يحتاج تحقق / very fast growth — verify")
    if not desc: flags.append("وصف مفقود / missing description")
    return round(min(100,value)), round(velocity,1), age, lic, flags
def tier(s): return ("اكتشاف ساخن","Hot discovery") if s>=80 else ("واعد","Promising") if s>=60 else ("تحت المراقبة","Watchlist")
def enrich(repo,today=None):
    s,vel,age,lic,flags=score(repo,today)
    key,ar,en=classify((repo.get("name") or "")+" "+(repo.get("description") or "")+" "+" ".join(repo.get("topics") or []))
    what_ar,what_en,who_ar,who_en=EXPLAIN[key]
    tar,ten=tier(s)
    return {"name":repo["full_name"],"url":repo["html_url"],"description":repo.get("description") or "",
      "stars":repo.get("stargazers_count",0),"forks":repo.get("forks_count",0),"language":repo.get("language") or "—",
      "created":repo["created_at"][:10],"age_days":age,"velocity":vel,"score":s,"tier_ar":tar,"tier_en":ten,
      "category":key,"category_ar":ar,"category_en":en,"license":lic,"flags":flags,
      "what_ar":what_ar,"what_en":what_en,"who_ar":who_ar,"who_en":who_en}
def fetch(days=60,limit=30,token=None):
    since=(date.today()-timedelta(days=days)).isoformat()
    q=urllib.parse.quote(f"topic:artificial-intelligence created:>{since} stars:>20")
    url=f"https://api.github.com/search/repositories?q={q}&sort=stars&order=desc&per_page={limit}"
    headers={"Accept":"application/vnd.github+json","User-Agent":"essentia-skopos-radar"}
    if token: headers["Authorization"]=f"Bearer {token}"
    req=urllib.request.Request(url,headers=headers)
    with urllib.request.urlopen(req,timeout=30) as r: data=json.load(r)
    items=sorted((enrich(x) for x in data.get("items",[])),key=lambda x:x["score"],reverse=True)
    return {"generated":date.today().isoformat(),"total_found":data.get("total_count",0),"items":items}
def report(data):
    lines=["# EΣΣΞNTIλ Skopos Radar ∞ — التقرير اليومي | Daily Report","",
      f"**التاريخ | Date:** {data['generated']} · **تم فحص | Scanned:** {len(data['items'])} · **المجموع | Total found:** {data['total_found']}",""]
    for i,x in enumerate(data["items"],1):
        flags="؛ ".join(x["flags"]) if x["flags"] else "لا تنبيهات / no flags"
        lines += [f"## {i}. [{x['name']}]({x['url']}) — {x['score']}/100",
          f"**{x['category_ar']} · {x['tier_ar']} · {x['stars']} نجمة · {x['license']}**","",
          f"ما هي؟ {x['what_ar']} الفائدة: اكتشاف مبكر قبل الانتشار. لمن؟ {x['who_ar']} كيف تعمل؟ راجع وصف المشروع وتوثيقه قبل الاستخدام.",
          f"الوصف الأصلي: {x['description'] or '—'}",f"تنبيهات: {flags}","",
          f"**{x['category_en']} · {x['tier_en']} · {x['stars']} stars · {x['license']}**","",
          f"What: {x['what_en']} Benefit: early discovery before it goes mainstream. For: {x['who_en']} How: review the project description and documentation before use.",
          f"Original description: {x['description'] or '—'}",f"Flags: {flags}",""]
    lines += ["---","نُشر بواسطة Essentia Enterprise. الدرجة مؤشر اكتشاف، وليست ضماناً للأمان أو الجودة.",
      "Published by Essentia Enterprise. The score is a discovery signal, not a safety or quality guarantee.",""]
    return "\n".join(lines)
