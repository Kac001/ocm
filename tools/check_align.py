#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only alignment audit for a Visual OCM .ocmprj project.
Usage: python3 tools/check_align.py <project_dir_or_ocmprj>
Rules (C-515): every control with top-level Align must have a non-empty value
(TopLeft/TopCenter/TopRight); every LookAndFeel/*/Text/Effect/Align must be non-empty;
Progress/Text/Pos non-empty if Text exists.
Exit code 0 = no issues, 1 = issues found.
"""
import os, sys, xml.etree.ElementTree as ET
TOP_TYPES={'Text','Input','Clock','KbInput','KbLimits','TextScrolling'}
TOP_ALLOWED={'TopLeft','TopCenter','TopRight'}
LNF_TYPES={'AssignBtn','BitButton','CheckBtn','InchingBtn','KeyBtn','LinkBtn','MenuBtn','MenuItem','SpinBtn'}

def main():
    if len(sys.argv)<2:
        print(__doc__); return 2
    arg=sys.argv[1]
    path=arg if os.path.isfile(arg) else os.path.join(arg,'project.ocmprj')
    r=ET.parse(path).getroot()
    issues=[]
    for pg in r.findall('./Pages/Page'):
        pid=pg.findtext('Prop/ID'); pname=pg.findtext('Prop/Name') or ''
        for it in pg.findall('./Items/Item'):
            t=it.attrib.get('Type'); iid=it.findtext('ID')
            if t in TOP_TYPES:
                el=it.find('Align'); v=(el.text or '').strip() if el is not None else ''
                if not v: issues.append((pid,pname,t,iid,'missing/empty top-level Align'))
                elif v not in TOP_ALLOWED: issues.append((pid,pname,t,iid,'unexpected top-level Align: '+v))
            if t in LNF_TYPES:
                for state in ('Normal','Pressed'):
                    for al in it.findall('./LookAndFeel/%s/Text/Effect/Align'%state):
                        v=(al.text or '').strip()
                        if not v: issues.append((pid,pname,t,iid,'empty LookAndFeel/%s/Text/Effect/Align'%state))
            if t=='Progress':
                tx=it.find('Text')
                if tx is not None:
                    pos=(tx.findtext('Pos') or '').strip()
                    if not pos: issues.append((pid,pname,t,iid,'Progress Text/Pos empty'))
    print('pages=%d issues=%d'%(len(r.findall('./Pages/Page')),len(issues)))
    for iss in issues[:80]:
        print('PAGE %s %s: %s ID %s — %s'%iss)
    if len(issues)>80: print('... %d more'%(len(issues)-80))
    return 1 if issues else 0

if __name__=='__main__':
    sys.exit(main())
