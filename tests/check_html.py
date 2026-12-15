from pathlib import Path
from html.parser import HTMLParser
class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.labels=[]; self.fragments=[]; self.h1=0; self.main=0; self.lang=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag=='html': self.lang=a.get('lang')
        if tag=='h1': self.h1+=1
        if tag=='main': self.main+=1
        if tag=='label' and 'for' in a: self.labels.append(a['for'])
        if tag=='a' and a.get('href','').startswith('#'): self.fragments.append(a['href'][1:])
for p in sorted(Path(__file__).resolve().parents[1].glob('*.html')):
    a=Audit(); a.feed(p.read_text(encoding='utf-8'))
    assert a.lang=='en' and a.h1==1 and a.main==1, p
    assert len(a.ids)==len(set(a.ids)), p
    assert all(i in a.ids for i in a.labels+a.fragments),p
    print('PASS',p.name)
