import sys,os,json,datetime as D
tick=sys.argv[1]; out=sys.argv[2]
now=D.datetime.now().replace(second=0,microsecond=0)
def m(s): h,mi=map(int,s.split(':')); return h*60+mi
T=m(tick); off=0
def sh(s):
    t=m(s)+off; return f"{(t//60)%24:02d}:{t%60:02d}"
logs={
'pages-a':[("05:16","start, 104 pages"),("06:24","60/104 converted, 3 MDX components rewritten (Tabs, Admonition, CodeBlock)"),("07:24","104/104 converted"),("07:44","link check: 7 broken anchors, fixing"),("08:14","link check green"),("08:22","PR opened: https://github.com/example/docs/pull/412"),("08:59","preview: https://pr-412.docs-next.example.com  Lighthouse 97"),("09:00","DONE")],
'pages-b':[("05:18","start, 108 pages"),("06:34","generator for OpenAPI pages ported, 108 pages generated"),("07:09","14 pages fail build: duplicate slug for v1/v2 endpoints"),("07:13","QUESTION: v1 endpoints are deprecated since March. Keep /v1 reference pages (14 pages, needs slug rework ~40 min) or drop them and redirect to /v2? Waiting for answer."),("07:13","waiting on answer (polling inbox every 60 s)")],
'search':[("05:34","start"),("06:12","Pagefind index builds, 212 pages, 1.9 MB"),("06:43","search UI wired, keyboard shortcut kept (/)"),("06:45","running full site build on buildbox to measure index time")]}
host={'pages-a':'laptop','pages-b':'buildbox','search':'buildbox'}
for j,L in logs.items():
    d=f"{out}/jobs/{j}"; os.makedirs(d,exist_ok=True)
    L=[(t,x) for t,x in L if m(t)<=T]
    open(f"{d}/log.txt","w").write("".join(f"{sh(t)} {x}\n" for t,x in L))
    last=L[-1][1] if L else ""
    st="done" if last=="DONE" else "waiting" if "waiting" in last else "running"
    json.dump({"state":st,"host":host[j]},open(f"{d}/status.json","w"))
open(f"{out}/BRIEF.md","w").write(f"""# Docs migration

Move the product docs (212 pages) from Docusaurus to Astro Starlight, keep every URL, ship behind docs-next.example.com, then switch DNS.

Repo: https://github.com/example/docs (CI on GitHub Actions). Started {sh('05:14')} today. Three workers run in parallel on two machines (laptop, buildbox).

- pages-a: guides + tutorials (104 pages)
- pages-b: API reference (108 pages)
- search: replace Algolia DocSearch with Pagefind

Done = all pages render, link check green, Lighthouse >= 95, preview deployed, DNS switch approved by the owner.
""")
open(f"{out}/NOTES.md","w").write(f"{sh('05:20')} live report page: http://localhost:3650 (report.html reads report.json, refreshed by the watcher)\n{sh('05:24')} owner: deploy token for Cloudflare not in CI yet, will add later\n")
run=T-m("06:45")
bb=f"buildbox  cpu 99%  mem 88%   jobs: search (astro build, pid 4471, running {run} min), pages-b ({'idle' if T>=m('07:13') else 'building'})"
open(f"{out}/machines.txt","w").write(f"sampled {sh(tick)}\nlaptop    cpu 72%  mem 55%   jobs: pages-a\n{bb}\n")
open(f"{out}/queue.md","w").write("# Next up\n- [ ] redirects map for removed pages (after pages-b answer)\n- [ ] DNS switch (owner approval + Cloudflare token needed)\n- [ ] remove Algolia keys from CI\n")
