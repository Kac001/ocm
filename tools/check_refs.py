#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only compile-semantics audit for a Visual OCM .ocmprj project.
Checks (C-516..C-519):
  1) Item Type="Image": File.ID must not reuse an <Images> library ID (<8192 collision)
  2) Font IDs used by controls must exist and be Checked=true in fonts/fonts.xml
  3) STR registers must have LCID
  4) SrcStatic/Value on numeric registers must be an integer within Min..Max
Usage: python3 tools/check_refs.py <project_dir_or_ocmprj>
Exit 0 = no issues, 1 = issues.
"""
import os, sys, xml.etree.ElementTree as ET
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    if len(sys.argv)<2: print(__doc__); return 2
    arg=sys.argv[1]; base=arg if os.path.isdir(arg) else os.path.dirname(arg)
    path=arg if os.path.isfile(arg) else os.path.join(arg,'project.ocmprj')
    r=ET.parse(path).getroot(); issues=[]
    # images: every image-ref struct (element with child Src + ID) must use >=8193
    for it in r.findall('./Pages/Page/Items/Item')+r.findall('./Menus/Menu/Items/Item')+r.findall('./Keyboards/Keyboard/Items/Item'):
        iid=it.findtext('ID') or '?'; typ=it.attrib.get('Type','?')
        for el in it.iter():
            if el is it: continue
            if el.find('Src') is None or el.find('ID') is None: continue
            fid=(el.findtext('ID') or '').strip()
            if not fid.isdigit(): continue
            if int(fid)<8192:
                where='LookAndFeel image' if el.tag=='Image' and el in it.findall('./LookAndFeel/*/Image') else el.tag
                issues.append(('IMAGE','ID %s (%s)'%(iid,typ),'%s ID=%s <8192; use >=8193 separate image reference ID (otherwise missing at runtime/compile)'%(where,fid)))
    # fonts
    fonts=os.path.join(base,'fonts','fonts.xml')
    fmap={}
    if os.path.exists(fonts):
        fr=ET.parse(fonts).getroot()
        for f in fr.findall('Font'):
            fmap[f.findtext('ID')]=((f.findtext('Checked') or '').lower()=='true', f.findtext('Name') or '')
    for it in r.findall('.//Item'):
        fe=it.find('Font')
        if fe is not None:
            fid=(fe.text or '').strip()
            if fid not in fmap: issues.append(('FONT','ID %s'%it.findtext('ID'),'font ID %r not found in fonts.xml'%fid))
            elif not fmap[fid][0]: issues.append(('FONT','ID %s'%it.findtext('ID'),'font ID %s (%s) is not Checked=true'%(fid,fmap[fid][1])))
    # LookAndFeel: text label requires same-state Image (C-524)
    for it in r.findall('./Pages/Page/Items/Item')+r.findall('./Menus/Menu/Items/Item')+r.findall('./Keyboards/Keyboard/Items/Item'):
        lf=it.find('LookAndFeel')
        if lf is None: continue
        iid=it.findtext('ID') or '?'; typ=it.attrib.get('Type','?')
        for state in ('Normal','Pressed'):
            st=lf.find(state)
            if st is None: continue
            lbl=(st.findtext('Text/Label') or '').strip()
            if not lbl: continue
            src=st.findtext('Image/Src')
            if not src or not src.strip():
                issues.append(('LOOKFEEL','ID %s (%s)'%(iid,typ),'LookAndFeel/%s has Text Label %r but no Image; simulator/device will not render it (C-524)'%(state,lbl)))
    # registers
    regs={}
    for reg in r.findall('./Regs/Reg'):
        addr=reg.findtext('Addr'); typ=reg.findtext('Type')
        regs[addr]={'type':typ,'min':reg.findtext('Min'),'max':reg.findtext('Max'),'lcid':reg.find('LCID') is not None}
        if typ=='STR' and reg.find('LCID') is None:
            issues.append(('REG',addr,'STR register missing <LCID> (e.g. 0x804); Input binding may report no register'))
    # static values
    def check_val(it, tag):
        el=it.find(tag)
        if el is None: return
        reg=it.findtext('Reg')
        if reg is None or reg not in regs: return
        info=regs[reg]; val=(el.text or '').strip()
        if info['type'] in ('U8','U16') and val!='':
            try:
                n=int(val,0)
                lo=int(info['min']) if info['min'] not in (None,'') else 0
                hi=int(info['max']) if info['max'] not in (None,'') else (255 if info['type']=='U8' else 65535)
                if not (lo<=n<=hi): issues.append(('STATIC','ID %s'%it.findtext('ID'),'%s=%r out of range %d..%d for Reg %s(%s)'%(tag,val,lo,hi,reg,info['type'])))
            except Exception:
                issues.append(('STATIC','ID %s'%it.findtext('ID'),'%s=%r is not an integer for unsigned Reg %s(%s)'%(tag,val,reg,info['type'])))
    for it in r.findall('./Pages/Page/Items/Item')+r.findall('./Menus/Menu/Items/Item')+r.findall('./Keyboards/Keyboard/Items/Item'):
        check_val(it,'SrcStatic')
        if it.attrib.get('Type')=='CheckBtn': check_val(it,'Value')
    print('pages=%d issues=%d'%(len(r.findall('./Pages/Page')),len(issues)))
    for cat,who,msg in issues[:80]:
        print('%s %s: %s'%(cat,who,msg))
    if len(issues)>80: print('... %d more'%(len(issues)-80))
    return 1 if issues else 0

if __name__=='__main__':
    sys.exit(main())
