import re, glob
def fix(path):
    lines=open(path,encoding="utf-8").read().split("\n")
    out=[]
    for ln in lines:
        if ln.startswith("**【"):
            ln=ln.replace("p10–p13（语法见 p30）","p10–p13、p30")
            ln=ln.replace("p27（ref_opt 清单另见 p32）","p27、p32")
            ln=ln.replace("p21（以示例出现，课件未单独定义）","p21")
            ln=re.sub(r' p(\d+) \+ p', r' p\1、p', ln)
            # normalize （…） leftover note in markers
        out.append(ln)
    open(path,"w",encoding="utf-8").write("\n".join(out))
for f in glob.glob(r".work\draft\def-sql\*.md"):
    fix(f)
print("done")
