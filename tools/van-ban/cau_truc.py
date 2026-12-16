import re,json,sys,unicodedata
RN={'I':1,'V':5,'X':10,'L':50,'C':100}
def roman(s):
    t=0
    for i,ch in enumerate(s):
        v=RN[ch]; t+= -v if i+1<len(s) and RN[s[i+1]]>v else v
    return t
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=re.sub(r'⟨(\d+)⟩',lambda m:{'2':'\u00b2','3':'\u00b3'}.get(m.group(1),m.group(1)),s)
    s=s.replace('\u00d0','\u0110').replace('\u00f0','\u0111')
    s=s.replace('\u00a0',' ').replace('\u200b','').replace('\ufeff','').replace('\t',' ')
    return re.sub(r'\s+',' ',s).strip()
MK=re.compile(r'⟦(\w+)⟧')
def parse(paras):
    """-> list of chapters: {phan, so, so_la_ma, ten, muc:[...], dieu:[{so,ten,doan:[(text,[fn])]}]}"""
    dieu_since_muc=False;chs=[];phan=None;cur=None;muc=None;pending=None;dieu=None;pre=[]
    for raw in paras:
        p=norm(raw)
        if not p: continue
        clean=norm(MK.sub('',p)); fns=MK.findall(p)
        if re.match(r'^\((Tiếp theo|Xem tiếp)',clean): continue
        m=re.match(r'^Phần thứ (\w+)$',clean,re.I)
        if m and len(clean)<30:
            if phan and phan['ten'].lower()==clean.lower(): pending='skip_phan';continue
            phan={'ten':clean,'tieu_de':None};pending='phan';continue
        m=re.match(r'^(?:Chương|CHƯƠNG) ([IVXLC]+)\b\s*(.*)$',clean)
        if m and chs and chs[-1]['la_ma']==m.group(1): cur=chs[-1];pending='skip_chuong';continue
        if m:
            rest=m.group(2).strip()
            cur={'phan':phan,'so':roman(m.group(1)),'la_ma':m.group(1),'ten':'' if rest.startswith('(') else rest,'bai_bo':'bãi bỏ' in rest,'fns':fns,'dieu':[],'muc':[]};chs.append(cur);pending=None if (rest and not rest.startswith('(')) or 'bãi bỏ' in rest else 'chuong';dieu=None;continue
        if pending in('skip_phan','skip_chuong') and clean.isupper(): continue
        m=re.match(r'^(Tiểu mục|Mục) ([IVX]+|\d+)\b\s*(.*)$',clean)
        if m and cur:
            if m.group(1)=='Mục' and cur['muc'] and cur['muc'][-1]['so']==m.group(2) and not dieu_since_muc: pending='skip_muc';continue
            muc={'so':m.group(2),'ten':m.group(3),'loai':m.group(1),'tieu_de':clean};cur['muc'].append(muc);pending='muc';dieu=None;dieu_since_muc=False;continue
        if pending=='skip_muc' and clean.isupper(): continue
        m=re.match(r'^Điều (\d+[a-zđ]?)(?:\.\s*(.*)|\s*)$',clean)
        if m and (cur is None or cur['phan'] is not phan):
            cur={'phan':phan,'so':0,'la_ma':'','ten':(phan or {}).get('tieu_de') or '','bai_bo':False,'fns':[],'dieu':[],'muc':[]};chs.append(cur);muc=None
        if m:
            dieu_since_muc=True
            dieu={'so':m.group(1),'ten':m.group(2) or '','muc':muc['so'] if muc and cur['muc'] and muc is cur['muc'][-1] else None,'tieu_de_fns':fns,'doan':[]}
            cur['dieu'].append(dieu);pending=None;continue
        if pending=='phan': phan['tieu_de']=clean;pending=None;continue
        if pending=='chuong' and sum(ch.isupper() for ch in clean)>0.5*sum(ch.isalpha() for ch in clean) or (pending=='chuong' and not cur['ten']):
            cur['ten']=(cur['ten']+' '+clean).strip();cur['fns']+=fns;continue
        if pending=='muc' and (sum(ch.isupper() for ch in clean)>0.5*sum(ch.isalpha() for ch in clean) or not muc['ten']): muc['ten']=(muc['ten']+' '+clean).strip();continue
        if pending=='chuong': pending=None
        if dieu is not None: dieu['doan'].append([clean,fns])
        elif cur is None: pre.append([clean,fns])
        else: cur.setdefault('sau_tieu_de',[]).append([clean,fns])
    return pre,chs
if __name__=='__main__':
    pre,chs=parse(json.load(open(sys.argv[1]))['paras'])
    n=0
    for c in chs:
        nums=[d['so'] for d in c['dieu']]; n+=len(nums)
        print((c['phan'] or {}).get('ten'),'|',c['la_ma'],c['ten'][:50],'|',nums[0] if nums else '-',nums[-1] if nums else '-',len(nums), 'EXTRA' if c.get('sau_tieu_de') else '')
    print('TOTAL',n)
