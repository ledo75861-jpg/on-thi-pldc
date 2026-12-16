# PDF văn bản (Cong bao / datafiles) -> {paras, footnotes}; marker chu thich trong than -> ⟦n⟧
import pdfplumber,collections,json,sys,re
def lines_of(chars):
    d=collections.defaultdict(list)
    for ch in sorted(chars,key=lambda c:c['top']):
        k=None
        for t in d:
            if abs(t-ch['top'])<4: k=t;break
        d[ch['top'] if k is None else k].append(ch)
    return [sorted(d[t],key=lambda c:c['x0']) for t in sorted(d)]
def txt(l):
    s='';prev=None
    for c in l:
        if prev is not None and c['x0']-prev>1.5 and not s.endswith(' '): s+=' '
        s+=c['text'];prev=c['x1']
    return s
def run(src):
    pdf=pdfplumber.open(src)
    paras=[];fns={};cur_fn=None
    for pi,p in enumerate(pdf.pages):
        body=[c for c in p.chars if c['size']>=13.5]
        sup=[c for c in p.chars if c['size']<10.5]
        last_body=max([c['top'] for c in p.chars if c['size']>=13.5 and c['text'].strip()],default=0)
        fnc=[c for c in p.chars if 10.5<=c['size']<13.5 and c['top']>last_body and c['top']>50]
        if not body: continue
        fn_top=min([c['top'] for c in fnc if c['text'].strip()],default=1e9)
        # superscripts in body region -> markers
        bsup=[c for c in sup if c['top']<fn_top-5]
        fsup=[c for c in sup if c['top']>=fn_top-15]
        ls=lines_of(body)
        for c in bsup:
            best=min(ls,key=lambda l:abs(l[0]['top']-c['top']))
            if abs(best[0]['top']-c['top'])<10: best.append(dict(c,_m=1)); best.sort(key=lambda x:x['x0'])
        margin=min(l[0]['x0'] for l in ls if any(not c.get('_m') for c in l) and txt(l).strip())
        for l in ls:
            s='';prev=None;i=0
            while i<len(l):
                c=l[i]
                if c.get('_m'):
                    n=''
                    while i<len(l) and l[i].get('_m'): n+=l[i]['text'];i+=1
                    if n.strip(): s+='⟦%s⟧'%n.strip()
                    prev=l[i-1]['x1'];continue
                if prev is not None and c['x0']-prev>1.5 and not s.endswith(' '): s+=' '
                s+=c['text'];prev=c['x1'];i+=1
            if not s.strip(): continue
            st=s.strip()
            # bo so trang (dong chi co so, nam o cuoi trang) va dong chu ky so
            if re.fullmatch(r'\d{1,3}',st): continue
            if re.match(r'C[ÔO]NG B[ÁA]O\s*/\s*S[ốô]',st) or re.search(r'C[ÔO]NG B[ÁA]O/Số .*Ngày',st): continue
            if re.match(r'(Ký bởi|Người ký|Email|Cơ quan|Thời gian ký)\s*:',st): continue
            first=next((c for c in l if not c.get('_m') and c['text'].strip()),None)
            if first is None:
                paras[-1]=paras[-1].rstrip()+st;continue
            if first['x0']>margin+8 or not paras: paras.append(st)
            else: paras[-1]=paras[-1].rstrip()+' '+st
        # footnotes
        fl=lines_of(fnc+[dict(c,_m=1) for c in fsup])
        for l in fl:
            m=''.join(c['text'] for c in l if c.get('_m')).strip()
            t=txt([c for c in l if not c.get('_m')]).strip()
            if m: cur_fn=m; fns[m]=t
            elif t and cur_fn: fns[cur_fn]=(fns[cur_fn]+' '+t).strip()

    return paras,fns
if __name__=='__main__':
    paras,fns=run(sys.argv[1])
    json.dump({'paras':paras,'footnotes':fns},open(sys.argv[2],'w'),ensure_ascii=False)
