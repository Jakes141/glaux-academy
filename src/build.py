import glob,os,sys
d=os.path.dirname(os.path.abspath(__file__))
data="const TOPICS=[];function T(x){TOPICS.push(x)}\n"+"\n".join(open(f).read() for f in sorted(glob.glob(d+"/aqa/*.js")))
html=open(d+"/app.html").read().replace("/*DATA*/",data.replace("</","<\\/"))
open(d+"/index.html","w").write(html)
print(len(html))
