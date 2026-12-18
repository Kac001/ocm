#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the ocm_docs package (no third-party deps). Exit 0 = ok, 1 = errors."""
import os, re, json, glob, sys, xml.etree.ElementTree as ET

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS=os.path.dirname(ROOT)
errs=[]; warns=[]
def err(m): errs.append(m)

# 1. JSON parse
for f in glob.glob(os.path.join(ROOT,'schema','*.json')):
    try: json.load(open(f,encoding='utf-8'))
    except Exception as e: err('schema JSON invalid %s: %s'%(f,e))
try:
    K=json.load(open(os.path.join(ROOT,'ocm-knowledge.json'),encoding='utf-8'))
except Exception as e:
    print('FATAL knowledge json:',e); sys.exit(1)

# 2. models
ids=[m['id'] for m in K['models']]
if len(ids)!=57: err('expected 57 models, got %d'%len(ids))
if len(set(ids))!=len(ids): err('duplicate model ids')
for m in K['models']:
    if m['w']<=0 or m['h']<=0: err('bad model size %s'%m['id'])

# 3. types/templates
types=[t['type'] for t in K['types']]
if len(types)!=34: err('expected 34 types, got %d'%len(types))
acc=[t['type'] for t in K['types'] if t['accept']]
if len(acc)!=32: err('expected 32 accepted types, got %d'%len(acc))
if set(types)!=set(K['templates'].keys()): err('types/templates mismatch')
valid_ctypes={'text','multiline','number','decimal','bool','color','hex','enum','bitflags','image-ref','register-ref','font-ref','page-ref','menu-ref','keyboard-ref','struct','userdata','readonly'}
for t in types:
    tpl=K['templates'][t]
    doc=os.path.join(ROOT,tpl['doc'])
    if not os.path.exists(doc): err('missing doc %s'%tpl['doc'])
    names=[f['NAME'] for f in tpl['fields']]
    if len(names)!=len(set(names)): err('dup field names in %s'%t)
    for f in tpl['fields']:
        for k in ('NAME','CAPTION','CTYPE','XML'):
            if k not in f: err('%s field %s missing %s'%(t,f.get('NAME'),k))
        if f.get('CTYPE') not in valid_ctypes: err('%s field %s bad CTYPE %s'%(t,f.get('NAME'),f.get('CTYPE')))
        if f.get('STATUS') and f['STATUS'] not in ('verified','schema','tbd'): err('bad status %s'%f)

# 3b. default fonts assets
font_dir=os.path.join(ROOT,'assets','fonts')
font_xml=os.path.join(font_dir,'fonts.xml')
if not os.path.exists(font_xml):
    err('missing assets/fonts/fonts.xml')
else:
    try:
        fr=ET.parse(font_xml).getroot()
        fids=[f.findtext('ID') for f in fr.findall('Font')]
        if len(fids)!=15: err('expected 15 fonts in assets/fonts/fonts.xml, got %d'%len(fids))
        if len(set(fids))!=len(fids): err('duplicate font IDs')
        for f in fr.findall('Font'):
            for tag in ('SBCFile','MBCFile'):
                fn=f.findtext(tag)
                if fn and not os.path.exists(os.path.join(font_dir,fn)):
                    err('missing font file assets/fonts/%s'%fn)
        bins=[x for x in os.listdir(font_dir) if x.endswith('.bin')]
        if len(bins)!=16: err('expected 16 .bin files in assets/fonts, got %d'%len(bins))
        kf=K.get('fonts',{})
        if kf.get('count')!=len(fids): err('knowledge fonts count mismatch')
        if [x['id'] for x in kf.get('items',[])]!=[int(x) for x in fids]: err('knowledge font ids mismatch assets fonts.xml')
        if not kf.get('required'): err('knowledge fonts.required must be true')
    except Exception as e:
        err('font assets check failed: %s'%e)

# 3c. default config assets
cfg_dir=os.path.join(ROOT,'assets','config')
for fn in ('initparams.xml','sysregs.xml'):
    if not os.path.exists(os.path.join(cfg_dir,fn)):
        err('missing assets/config/%s'%fn)
if os.path.exists(os.path.join(cfg_dir,'sysregs.xml')):
    try:
        sr=ET.parse(os.path.join(cfg_dir,'sysregs.xml')).getroot()
        nreg=len(sr.findall('.//Reg'))
        kc=K.get('config',{})
        if kc.get('sysregsCount')!=nreg: err('knowledge config.sysregsCount mismatch (%s vs %s)'%(kc.get('sysregsCount'),nreg))
        if kc.get('required') is not True: err('knowledge config.required must be true')
        if nreg!=26: warns.append('assets/config/sysregs.xml has %d registers (expected 26 from T500 sample)'%nreg)
    except Exception as e:
        err('config assets check failed: %s'%e)
if not K.get('packaging',{}).get('outputDirRequired'): err('knowledge packaging.outputDirRequired must be true')
lp=K.get('lookAndFeelPolicy',{})
if not lp.get('textRequiresSameStateImage'): err('knowledge lookAndFeelPolicy.textRequiresSameStateImage must be true')
if 'C-524' not in lp.get('constraints',[]): err('knowledge lookAndFeelPolicy.constraints must include C-524')
if not K.get('fonts',{}).get('useOnlyChecked'): err('knowledge fonts.useOnlyChecked must be true')
if not K.get('registers',{}).get('strRequiresLcid'): err('knowledge registers.strRequiresLcid must be true')
if K.get('imagePolicy',{}).get('imageControlFileIdMin')!=8193: err('knowledge imagePolicy.imageControlFileIdMin must be 8193')
if K.get('imagePolicy',{}).get('allImageRefsMinId')!=8193: err('knowledge imagePolicy.allImageRefsMinId must be 8193')
if K.get('imagePolicy',{}).get('lookAndFeelImageMinId')!=8193: err('knowledge imagePolicy.lookAndFeelImageMinId must be 8193')
if not K.get('imagePolicy',{}).get('fileIdMustNotEqualLibraryId'): err('knowledge imagePolicy.fileIdMustNotEqualLibraryId must be true')
ap=K.get('alignmentPolicy',{})
if not ap.get('required'): err('knowledge alignmentPolicy.required must be true')
if ap.get('allowEmpty') is not False: err('knowledge alignmentPolicy.allowEmpty must be false')
if ap.get('topLevelAllowed')!=['TopLeft','TopCenter','TopRight']: err('knowledge alignmentPolicy.topLevelAllowed mismatch')
if 'C-515' not in ap.get('constraint',''): err('knowledge alignmentPolicy.constraint must include C-515')
# z-order metadata
zo=K.get('zOrder',{})
if zo.get('direction')!='first-is-top': err('knowledge zOrder.direction must be first-is-top')
if not zo.get('stableSort'): err('knowledge zOrder.stableSort must be true')
ztypes=set()
for layer in zo.get('layers',[]):
    ztypes.update(layer.get('types',[]))
acc_types=set(acc)
if not acc_types.issubset(ztypes): err('zOrder layers missing types: %s'%(sorted(acc_types-ztypes)))
if not zo.get('fullPageImage',{}).get('mustBeLast'): err('knowledge zOrder.fullPageImage.mustBeLast must be true')
# 3d. image policy + themes assets
ip=K.get('imagePolicy',{})
if not ip.get('requireImageByDefault'): err('knowledge imagePolicy.requireImageByDefault must be true')
if not ip.get('realControlsMustBeReal'): err('knowledge imagePolicy.realControlsMustBeReal must be true')
theme_dir=os.path.join(ROOT,'assets','themes')
if not os.path.isdir(theme_dir):
    err('missing assets/themes directory')
else:
    theme_imgs=[]
    for dp,dn,fn in os.walk(theme_dir):
        for x in fn:
            if x.lower().endswith(('.png','.bmp')): theme_imgs.append(x)
    if len(theme_imgs)!=65: err('expected 65 theme images, got %d'%len(theme_imgs))
    if ip.get('themesCount')!=len(theme_imgs): err('knowledge imagePolicy.themesCount mismatch')

# 4. C-xxx / D-xx references resolve
constraint_ids=set(re.findall(r'\*\*\[(C-\d+)\]\*\*', open(os.path.join(ROOT,'03-constraints.md'),encoding='utf-8').read()))
for cid in ('C-515','C-516','C-517','C-518','C-519','C-520','C-521','C-522','C-523','C-524','C-525','C-707','C-710','C-711','C-712','C-713','C-714','C-715','C-807','C-808','C-809'):
    if cid not in constraint_ids: err('missing constraint %s'%cid)
disc_ids=set(re.findall(r'\*\*(D-\d+)\*\*', open(os.path.join(ROOT,'21-discrepancies.md'),encoding='utf-8').read()))
for md in glob.glob(os.path.join(ROOT,'**','*.md'),recursive=True):
    s=open(md,encoding='utf-8').read()
    for c in re.findall(r'\[(C-\d+)\]',s):
        if c not in constraint_ids: err('%s references unknown %s'%(os.path.relpath(md,ROOT),c))
    for d in re.findall(r'\[(D-\d+)\]',s):
        if d not in disc_ids: err('%s references unknown %s'%(os.path.relpath(md,ROOT),d))
if not constraint_ids: err('no constraints parsed')

# 5. knowledge constraints match 03
k_cids={c['id'] for c in K.get('constraints',[])}
if k_cids!=constraint_ids: err('knowledge constraints mismatch 03-constraints.md: missing %s extra %s'%(constraint_ids-k_cids,k_cids-constraint_ids))

# 6. widget docs links
for f in glob.glob(os.path.join(ROOT,'09-widgets','*.md')):
    s=open(f,encoding='utf-8').read()
    for link in re.findall(r'\]\(([^)]+\.md)\)',s):
        if not os.path.exists(os.path.join(os.path.dirname(f),link)) and not os.path.exists(os.path.join(ROOT,link)): err('%s broken link %s'%(os.path.basename(f),link))

# 7. cross-check verified types against samples (warnings only)
samples=[os.path.join(WS,'ocm_samples/extracted/T500-5D/project.ocmprj'),
         os.path.join(WS,'ocm_samples/extracted2/jinpeng/金鹏液晶屏工程---20260812/project.ocmprj'),
         os.path.join(WS,'ocm_samples/extracted2/monitor/多参数监护仪液晶屏工程--2023.12.28/project.ocmprj')]
seen={}
for p in samples:
    if not os.path.exists(p): continue
    r=ET.parse(p).getroot()
    for it in r.findall('./Pages/Page/Items/Item')+r.findall('./Keyboards/Keyboard/Items/Item')+r.findall('./Menus/Menu/Items/Item'):
        t=it.attrib.get('Type'); seen.setdefault(t,set()).update(c.tag for c in it)
for t in types:
    tpl=K['templates'][t]
    if tpl['status']=='verified' and t in seen:
        missing=[f['NAME'] for f in tpl['fields'] if '.' not in f['XML'] and f['NAME'] not in seen[t] and not f.get('STATUS')=='schema']
        if missing: warns.append('%s: fields not present in samples: %s'%(t,', '.join(missing)))
    if tpl['status']=='verified' and t not in seen: warns.append('%s marked verified but not found in samples'%t)

# 8. XSD/XML sanity: parse sample projects & validate via xmllint if present
def validate_xsd():
    xsd_path=os.path.join(ROOT,'schema','ocmprj.xsd')
    try:
        from lxml import etree
        xsd=etree.XMLSchema(etree.parse(xsd_path))
        for p in samples:
            if not os.path.exists(p): continue
            d=etree.parse(p)
            if not xsd.validate(d):
                err('XSD %s: %s'%(os.path.basename(os.path.dirname(p)),'; '.join(str(e)[:200] for e in xsd.error_log[:3])))
        return True
    except ImportError:
        pass
    import shutil, subprocess
    xmllint=shutil.which('xmllint')
    if xmllint:
        for p in samples:
            if not os.path.exists(p): continue
            r=subprocess.run([xmllint,'--noout','--schema',xsd_path,p],capture_output=True,text=True)
            if r.returncode!=0: err('xmllint %s: %s'%(os.path.basename(os.path.dirname(p)),(r.stderr or '').strip()[:300]))
        return True
    warns.append('no lxml/xmllint: XSD validation skipped (JSON knowledge checks still run)')
    return False
validate_xsd()

for w in warns: print('WARN:',w)
for e in errs: print('ERROR:',e)
print('RESULT: %d errors, %d warnings; models=%d types=%d constraints=%d discrepancies=%d'%(len(errs),len(warns),len(ids),len(types),len(constraint_ids),len(disc_ids)))
sys.exit(1 if errs else 0)
