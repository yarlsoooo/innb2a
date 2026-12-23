import os, glob, re
for f in sorted(glob.glob(r".work\draft\def-sql\*.md")):
    lines=open(f,encoding="utf-8").read().split("\n")
    app=[i for i,l in enumerate(lines) if l.startswith("## 附录")]
    cut=app[0] if app else len(lines)
    main=[l for l in lines[:cut] if l.startswith("### ")]
    appx=[l for l in lines[cut:] if l.startswith("### ")]
    n_sql=len(re.findall(r'```sql', "\n".join(lines)))
    n_snip=len(re.findall(r'实测', "\n".join(lines)))
    print(f"{os.path.basename(f)}: main={len(main)} appendix={len(appx)} sql_blocks={n_sql} '实测'提到={n_snip} bytes={os.path.getsize(f)}")
