from pathlib import Path
import json, shutil
p=Path(__file__).parent
(p/'dist').mkdir(exist_ok=True)
if (p.parent/'logo.png').is_file():
    shutil.copyfile(p.parent/'logo.png',p/'dist/logo.png')
catalog=json.loads((p/'books/catalog.json').read_text())['books']
library=[]
for entry in catalog:
    item=json.loads((p/'books'/entry['file']).read_text())
    assert item['id']==entry['id'],'Book identity mismatch'
    assert item['book']['chapters'] and item['finalQuestions'],'Empty book'
    item.update(storageKey=entry['storageKey'],lessonKey=entry['lessonKey'],cover=entry.get('cover',item.get('cover')))
    if item.get('cover'):
        asset=p/item['cover']
        assert asset.is_file(),'Missing book cover'
        destination=p/'dist'/item['cover']
        destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(asset,destination)
    library.append(item)
assert len({x['id'] for x in library})==len(library),'Duplicate book id'
assert len({x['storageKey'] for x in library})==len(library),'Shared progress key'
assert len({x['lessonKey'] for x in library})==len(library),'Shared lesson key'
(p/'content.js').write_text('const libraryBooks='+json.dumps(library,ensure_ascii=False,indent=2)+';\n')
audits=[]
for entry in library:
    b=entry['book'];questions=[('c'+str(i)+'q'+str(j),q) for i,c in enumerate(b['chapters']) for j,q in enumerate(c['questions'])]+[('f'+str(i),q) for i,q in enumerate(entry['finalQuestions'])]
    audits.append({'id':entry['id'],'title':b['title'],'storyWords':b['curriculum']['storyWords'],'chapters':[
        {'chapter':i+1,'title':c['title'],'storyWords':c['wordTotal'],'pages':(len(c['text'])+1)//2,
         'terms':[{'term':w[0],'pattern':w[5]['pattern'],'storyChapters':[n+1 for n in w[5]['encounters']],'assessedBy':[id for id,q in questions if 'word:'+w[0] in q[5].get('targets',[])]} for w in c['words']],
         'structures':[{'id':g['id'],'title':g['labelEn'],'fromStory':g.get('fromStory'),'assessedBy':[id for id,q in questions if q[5].get('rule')==g['id']]} for g in c['grammar']['blocks']]}
        for i,c in enumerate(b['chapters'])],
        'exerciseCount':len(questions),'sentenceBuilders':sum(q[5].get('mode')=='tiles' for _,q in questions),
        'laterRetrievalItems':[id for id,q in questions if isinstance(q[5].get('revisitFrom'),int)],
        'lexicalInventoryValidation':'Not validated against the complete Oxford 700-headword inventory','sourceBooksAdded':[]})
(p/'learning-audit.json').write_text(json.dumps({'books':audits},ensure_ascii=False,indent=2)+'\n')
html=(p/'shell.html').read_text()
for marker,file in [('CONTENT','content.js'),('CATALOG','catalog.js'),('LESSON','lesson.js'),('APP','app.js')]:
    assert html.count('/* '+marker+' */')==1,marker
    html=html.replace('/* '+marker+' */',(p/file).read_text())
(p/'dist/index.html').write_text(html)
print('Built dist/index.html')
