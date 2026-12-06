import os, re, io

version = os.environ['PDF_VERSION'][:7]
s = io.open('index.html', encoding='utf-8', newline='').read()
s2 = re.sub(r'src="Resume\.pdf(\?v=[^"]*)?"', 'src="Resume.pdf?v=' + version + '"', s)
assert s2 != s, 'iframe src for Resume.pdf not found'
io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
print('Resume.pdf cache-bust version set to', version)
