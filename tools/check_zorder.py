#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only z-order audit for a Visual OCM .ocmprj project.
Usage: python3 tools/check_zorder.py <project_dir_or_ocmprj> [--model OCM800480T500-5D]
Rules (C-520..C-523): <Items> is front-to-back; full-page Image must be last;
filled shapes containing other items must appear after those items.
Exit code 0 = no issues, 1 = issues found.
"""
import os, sys, json, xml.etree.ElementTree as ET
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K=json.load(open(os.path.join(ROOT,'ocm-knowledge.json'),encoding='utf-8'))
MODELS={m['id']:(m['w'],m['h']) for m in K['models']}
SHAPES={'Rect','RoundRect','Ellipse'}

def box(it):
    try:
        if it.attrib.get('Type')=='Line': return None
        return tuple(int(it.findtext(k)) for k in ('X','Y','Width','Height'))
    except Exception:
        return None

def center_in(a,b):
    ax,ay,aw,ah=a; bx,by,bw,bh=b
    if aw<=0 or ah<=0 or bw<=0 or bh<=0: return False
    cx,cy=bx+bw/2,by+bh/2
    return ax<=cx<=ax+aw and ay<=cy<=ay+ah and (aw*ah)>(bw*bh)*1.1

def main():
    if len(sys.argv)<2:
        print(__doc__); return 2
    arg=sys.argv[1]
    path=arg if os.path.isfile(arg) else os.path.join(arg,'project.ocmprj')
    r=ET.parse(path).getroot()
    model=sys.argv[sys.argv.index('--model')+1] if '--model' in sys.argv else r.get('Target')
    pw,ph=MODELS.get(model,(800,480))
    issues=[]
    pages=r.findall('./Pages/Page')
    for pg in pages:
        pid=pg.findtext('Prop/ID'); pname=pg.findtext('Prop/Name') or ''
        items=pg.findall('./Items/Item'); n=len(items)
        if not items: continue
        bk=(pg.findtext('Prop/Bk/Color') or '').strip().upper()
        # 1) full-page image: no non-Image item may come after it
        for idx,it in enumerate(items):
            if it.attrib.get('Type')!='Image': continue
            b=box(it)
            if not b: continue
            x,y,w,h=b
            full=(w>=pw*0.8 and h>=ph*0.8) or (x<=0 and y<=0 and w>=pw and h>=ph)
            if full:
                after=[it2 for it2 in items[idx+1:] if it2.attrib.get('Type')!='Image']
                if after:
                    issues.append((pid,pname,'full-page Image has non-Image items after it',it.findtext('ID'),'index %d/%d'%(idx,n-1)))
        # 2) filled shape containing a foreground item must come after it
        for i,it in enumerate(items):
            if it.attrib.get('Type') not in SHAPES: continue
            if (it.findtext('Filled') or 'true').lower()=='false': continue
            color=(it.findtext('Color') or '').strip().upper()
            if bk and color==bk: continue  # same as page background: invisible filler
            a=box(it)
            if not a: continue
            for j,jt in enumerate(items):
                if i==j: continue
                if jt.attrib.get('Type') in ('Line',): continue
                b=box(jt)
                if not b or not center_in(a,b): continue
                if i<j:
                    issues.append((pid,pname,'background appears before foreground',it.findtext('ID')+' (%s)'%it.attrib.get('Type'),'fg ID %s at index %d, bg index %d'%(jt.findtext('ID'),j,i)))
    print('pages=%d issues=%d'%(len(pages),len(issues)))
    for iss in issues[:60]:
        print('PAGE %s %s: %s — %s [%s]'%iss)
    if len(issues)>60: print('... %d more'%(len(issues)-60))
    return 1 if issues else 0

if __name__=='__main__':
    sys.exit(main())
