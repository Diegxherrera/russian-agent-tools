import re, pathlib, unicodedata
def cargar(path="verbos.txt"):
    secs=[]; cur=None; v=None
    for line in pathlib.Path(path).read_text(encoding="utf8").splitlines():
        if line.startswith("# "):
            n,t=line[2:].split(" | "); cur={"n":n,"t":t,"v":[]}; secs.append(cur)
        elif line.startswith("@ "):
            inf,mean,flags=[x.strip() for x in line[2:].split("|")]
            v={"inf":inf,"mean":mean,"flags":flags.split()}; cur["v"].append(v)
        elif re.match(r"^[fnres]:",line):
            k,val=line[0],line[2:].strip()
            v[k]=val.split() if k=="f" else val
    return secs
