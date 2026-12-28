from pathlib import Path
p=Path(__file__).parent
(p/'dist').mkdir(exist_ok=True)
if (p.parent/'logo.png').is_file():
    import shutil
    shutil.copyfile(p.parent/'logo.png',p/'dist/logo.png')
html=(p/'shell.html').read_text()
for marker,file in [('CONTENT','content.js'),('LESSON','lesson.js'),('APP','app.js')]:
    assert html.count('/* '+marker+' */')==1,marker
    html=html.replace('/* '+marker+' */',(p/file).read_text())
(p/'dist/index.html').write_text(html)
print('Built dist/index.html')
