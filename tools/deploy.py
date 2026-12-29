"""Copy the built app into revision/ with self-hosted fonts.
Usage: python3 tools/deploy.py /path/to/built/index.html"""
import re,sys,os
src=open(sys.argv[1]).read()
src=re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^>]*>\n?','',src)
src=src.replace('<link rel="preconnect" href="https://fonts.googleapis.com">','<link rel="preload" href="fonts/db5ae3568c.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/7c0cd66812.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="fonts/fonts.css?v=3">')
assert 'fonts.googleapis' not in src and 'fonts/fonts.css?v=3' in src
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
open(os.path.join(root,'revision','index.html'),'w').write(src)
print('deployed',len(src))
