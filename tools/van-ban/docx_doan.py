"""Đọc .docx: trả về danh sách đoạn (số chú thích thành ⟦id⟧) và nội dung chú thích cuối trang."""
import zipfile,re,sys,json
from xml.etree import ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def ptext(p, notes=None):
    out=[]
    sup=set()
    for r in p.iter(W+'r'):
        va=r.find(W+'rPr/'+W+'vertAlign')
        if va is not None and va.get(W+'val')=='superscript':
            for t in r.iter(W+'t'): sup.add(id(t))
    for el in p.iter():
        if el.tag==W+'t':
            tx=el.text or ''
            if id(el) in sup and tx.strip().isdigit() and notes is not None: out.append('⟨%s⟩'%tx.strip())
            else: out.append(tx)
        elif el.tag==W+'tab': out.append(' ')
        elif el.tag in (W+'br',W+'cr'): out.append(' ')
        elif el.tag==W+'footnoteReference' and notes is not None:
            out.append('⟦%s⟧'%el.get(W+'id'))
    return ''.join(out)
def run(path):
    z=zipfile.ZipFile(path)
    names={n.replace('\\','/'):n for n in z.namelist()}
    rd=lambda n: z.read(names[n])
    body=ET.fromstring(rd('word/document.xml')).find(W+'body')
    paras=[ptext(p,True) for p in body.iter(W+'p')]
    def fix(p):
        p=re.sub(r'⟨(\d+)⟩\s*(⟦\1⟧)',r'\2',p)
        p=re.sub(r'(⟦(\d+)⟧)\s*⟨\2⟩',r'\1',p)
        return p
    paras=[fix(p) for p in paras]
    left=[p for p in paras if '⟨' in p]
    if left: print('CANH BAO: so mu khong khop chu thich:',[x[:80] for x in left[:5]])
    fn={}
    if 'word/footnotes.xml' in names:
        for f in ET.fromstring(rd('word/footnotes.xml')).findall(W+'footnote'):
            fid=f.get(W+'id'); t=' '.join(ptext(p) for p in f.iter(W+'p')).strip(); fn[fid]=re.sub(r'^'+re.escape(fid)+r'\s+','',t)
    return paras,fn
if __name__=='__main__':
    paras,fn=run(sys.argv[1])
    json.dump({'paras':paras,'footnotes':fn},open(sys.argv[2],'w'),ensure_ascii=False)
