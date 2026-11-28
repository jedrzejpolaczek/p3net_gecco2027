import sys,re
f,pat=sys.argv[1],sys.argv[2]
t=open(f,encoding='utf-8',errors='replace').read()
pages=t.split('\f') if '\f' in t else re.split(r'=====PAGE \d+=====',t)[1:]
for i,p in enumerate(pages):
    flat=re.sub(r'\s+',' ',p)
    for m in re.finditer(pat,flat,re.I):
        print(f"p.{i+1}: ...{flat[max(0,m.start()-200):m.end()+200]}...")
