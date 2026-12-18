#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate 09-widgets/*.md and ocm-knowledge.json from curated definitions + suite models + real samples.
No third-party dependencies. Run: python3 tools/gen_widgets.py
"""
import os, re, json, glob, xml.etree.ElementTree as ET
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS = os.path.dirname(ROOT)
SUITE = os.path.join(WS, 'ocm_suite', 'visual_ocm_release_v35(2025_01_07)')
SAMPLES = [
    os.path.join(WS, 'ocm_samples/extracted/T500-5D/project.ocmprj'),
    os.path.join(WS, 'ocm_samples/extracted2/jinpeng/金鹏液晶屏工程---20260812/project.ocmprj'),
    os.path.join(WS, 'ocm_samples/extracted2/monitor/多参数监护仪液晶屏工程--2023.12.28/project.ocmprj'),
]

def F(name, caption, ctype='text', xml=None, req=False, options=None, value=None, status='verified', group=None, desc=None, cond=None):
    d = OrderedDict()
    d['NAME'] = name; d['CAPTION'] = caption; d['CTYPE'] = ctype
    d['XML'] = xml or ('./' + name)
    if req: d['REQUIRED'] = True
    if options: d['OPTIONS'] = options
    if value is not None: d['VALUE'] = value
    if status: d['STATUS'] = status
    if group: d['GROUP'] = group
    if cond: d['CONDITION'] = cond
    if desc: d['DESC'] = desc
    return d

def base():
    g = '控件参数'
    return [
        F('Locked','锁定','bool',req=True,value=False,group=g),
        F('Name','名称','text',req=True,group=g),
        F('ID','ID','number',req=True,group=g),
        F('X','X','number',req=True,group=g),
        F('Y','Y','number',req=True,group=g),
        F('Width','宽度','number',req=True,group=g),
        F('Height','高度','number',req=True,group=g),
    ]

ALIGN9 = ['TopLeft','TopCenter','TopRight','MiddleLeft','Center','MiddleRight','BottomLeft','BottomCenter','BottomRight']
ALIGN_CN = {'TopLeft':'左上','TopCenter':'中上','TopRight':'右上','MiddleLeft':'左中','Center':'居中','MiddleRight':'右中','BottomLeft':'左下','BottomCenter':'中下','BottomRight':'右下'}

def text_fields(with_text=True):
    g = '文本'
    fs = [
        F('Font','字体','font-ref',value=16,req=True,group=g,desc='必须引用 fonts.xml 中 Checked=true 的字体 ID（C-518）'),
        F('MarginH','水平边距','number',value=0,group=g),
        F('MarginV','垂直边距','number',value=0,group=g),
        F('LineGap','行间距','number',value=0,group=g),
        F('CharGap','字符间距','number',value=0,group=g),
        F('Align','对齐','enum',options=['TopLeft','TopCenter','TopRight'],value='TopLeft',req=True,group=g,desc='必填非空；按 UI/交互选择（C-515）'),
        F('BkMode','背景模式','enum',options=['Trans','Color','Image'],value='Trans',group='背景'),
        F('Color','颜色','color',value='0xFF000000',group=g),
    ]
    if with_text:
        fs.append(F('Text','文本','multiline',value='',group=g))
    return fs

def bk_extra():
    return [
        F('BkColor','背景色','color',cond='BkMode=Color',group='背景'),
        F('BkColorActive','激活背景色','color',status='schema',group='背景'),
        F('BkImage','背景图像','image-ref',status='schema',group='背景',cond='BkMode=Image'),
        F('BkImageActive','激活背景图像','image-ref',status='schema',group='背景'),
    ]

def lookfeel(status='verified'):
    g = '外观'
    return [F('LookAndFeel','外观','struct',group=g,status=status,
              desc='可选；可为空 <LookAndFeel />；含 Normal/Pressed → Image(image-ref) + Text{Label,Padding{Left,Top,Right,Bottom},Effect(Class=".solid"){Vertical,RightToLeft,Align(必填非空),Font{Size,Style,Unit,Family},Color}}；按钮标签 Align=Center，菜单项 MiddleLeft')]

PARAM_TYPES = {'Input','SpinBtn','CheckBtn','BitButton','Slider','Progress','Timer1','InchingBtn','AssignBtn','KeyBtn','LinkBtn','MenuBtn','MenuItem'}

WIDGETS = OrderedDict()
def W(t, family, caption, doc, status='verified', accept=True, desc='', fields=None, order=None, constraints=None, notes=None):
    WIDGETS[t] = dict(type=t, family=family, caption=caption, doc=doc, status=status, accept=accept,
                      desc=desc, fields=fields or [], order=order, constraints=constraints or [], notes=notes or [])

# f1
W('Rect','f1-basic','矩形','f1-rect.md',desc='纯色矩形，可填充或不填充（空心矩形）。',
  fields=base()+[F('Filled','填充','bool',value=True,group='外观'),F('Color','颜色','color',value='0xFF000000',group='外观')],
  order='Locked,Name,ID,X,Y,Width,Height,Filled,Color')
W('RoundRect','f1-basic','圆角矩形','f1-roundrect.md',desc='带圆角的矩形。',
  fields=base()+[F('Filled','填充','bool',value=True,group='外观'),F('Color','颜色','color',value='0xFF000000',group='外观'),F('Radius','圆角','number',value=5,group='外观')],
  order='Locked,Name,ID,X,Y,Width,Height,Filled,Color,Radius')
W('Ellipse','f1-basic','椭圆','f1-ellipse.md',desc='椭圆/圆形（由 Width/Height 决定扁率）。',
  fields=base()+[F('Filled','填充','bool',value=True,group='外观'),F('Color','颜色','color',value='0xFF000000',group='外观')],
  order='Locked,Name,ID,X,Y,Width,Height,Filled,Color')
W('Line','f1-basic','线','f1-line.md',desc='两点直线（无 Name/Width/Height，字段顺序特殊）。',
  fields=[F('ID','ID','number',req=True),F('Locked','锁定','bool',value=False,req=True),F('X1','X1','number',req=True),F('Y1','Y1','number',req=True),F('X2','X2','number',req=True),F('Y2','Y2','number',req=True),F('Color','颜色','color',value='0xFF000000')],
  order='ID,Locked,X1,Y1,X2,Y2,Color')

# f2
W('Text','f2-text','静态文本','f2-text.md',desc='静态文本显示，支持对齐、字体、颜色与多行文本。',
  fields=base()+text_fields()+[F('BkColor','背景色','color',cond='BkMode=Color',group='背景')],
  order='Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,Text,BkColor')
W('Input','f2-input','输入/动态文本','f2-input.md',desc='绑定寄存器的动态显示/输入控件（样本中大量用于数值与字符串显示）。',
  fields=base()+text_fields()+[
    F('ColorActive','激活颜色','color',value='0xFFFFFFFF',group='文本'),
    F('Reg','寄存器','register-ref',req=True,group='数据'),
    F('Keyboard','键盘','keyboard-ref',value=65534,group='输入'),
    F('Precision','小数位','number',value=-1,group='输入',desc='-1 表示按寄存器类型/整数显示'),
    F('Password','密码','bool',value=False,group='输入'),
    F('KbAppendMode','追加输入','bool',value=False,group='输入'),
    F('BkColor','背景色','color',cond='BkMode=Color',group='背景'),
    F('BkColorActive','激活背景色','color',group='背景'),
    F('BkImage','背景图像','image-ref',status='schema',group='背景'),
  ],
  order='Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,ColorActive,Reg,Keyboard,Precision,Password,KbAppendMode,BkColor,BkColorActive,BkImage')
W('TextScrolling','f2-text','滚动文本','f2-textscrolling.md',status='tbd',desc='滚动显示的文本；样本未出现，字段来自 pcl Tag / schema。',
  fields=base()+text_fields()+[
    F('ColorActive','激活颜色','color',status='schema',group='文本'),
    F('Direction','方向','enum',options=['L2R','R2L','T2B','B2T'],value='L2R',status='schema',group='滚动'),
    F('Interval','间隔','number',status='schema',group='滚动'),
    F('RegDistance','滚动距离寄存器','register-ref',status='schema',group='滚动'),
    F('RegText','滚动文本寄存器','register-ref',status='schema',group='滚动'),
    F('BkColorActive','激活背景色','color',status='schema',group='背景'),
  ], order='TBD（pcl Tag: Align,BkColor,BkColorActive,BkImage,BkImageActive,BkMode,CharGap,Color,ColorActive,Direction,Font,Interval,LineGap,MarginH,MarginV,RegDistance,RegText,Text）', constraints=['D-15'])
W('Clock','f2-text','时钟','f2-clock.md',desc='按模板显示日期/时间的文本（Text 使用 %yyyy/%MM/%dd 等占位符）。',
  fields=base()+text_fields(), order='Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,Text')
W('KbInput','f2-text','键盘输入','f2-kbinput.md',desc='键盘内部输入显示控件；真实样本仅出现在 Keyboards 的 Items 中（未出现在 Pages）。',
  fields=base()+[x for x in text_fields(with_text=False)]+[F('BkColor','背景色','color',cond='BkMode=Color',group='背景'),F('Text','文本','multiline',value='',group='文本')],
  order='Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,BkColor,Text',
  notes=['样本中仅作为键盘内部控件出现（Keyboards/*/Items）；不要在页面中当作普通输入框使用，页面输入请用 Input（D-14）。'])
W('KbLimits','f2-text','键盘限制','f2-kblimits.md',desc='键盘内部提示文本控件（样本显示 “Max Length 255”）；仅出现在 Keyboards 的 Items 中。',
  fields=base()+[x for x in text_fields(with_text=False)]+[F('BkColor','背景色','color',cond='BkMode=Color',group='背景'),F('Text','文本','multiline',value='',group='文本')],
  order='Locked,Name,ID,X,Y,Width,Height,Font,MarginH,MarginV,LineGap,CharGap,Align,BkMode,Color,BkColor,Text',
  notes=['样本中仅作为键盘内部控件出现（Keyboards/*/Items）；页面输入请用 Input（D-14）。'])
W('QRCode','f2-text','二维码','f2-qrcode.md',status='tbd',desc='显示二维码（内容来自寄存器）；样本未出现。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,status='schema',group='数据'),
    F('Color','颜色','color',status='schema',group='外观'),
    F('ErrLevel','纠错等级','number',status='schema',group='外观'),
    F('Margin','边距','number',status='schema',group='外观'),
    F('ScaleFactor','缩放因子','number',status='schema',group='外观'),
    F('Version','版本','text',status='schema',group='外观'),
  ], order='TBD', constraints=['D-07'])

# f3
W('AssignBtn','f3-button','赋值按钮','f3-assignbtn.md',desc='点击时把静态值/寄存器/输入值赋给目标寄存器。',
  fields=base()+[
    F('Reg','目标寄存器','register-ref',req=True,group='数据'),
    F('SrcType','源类型','enum',options=['Static','Reg','Input'],value='Input',group='数据'),
    F('SrcInput','输入值','text',cond='SrcType=Input',group='数据'),
    F('SrcReg','源寄存器','register-ref',status='schema',cond='SrcType=Reg',group='数据'),
    F('SrcStatic','静态值','text',status='schema',cond='SrcType=Static',group='数据'),
  ]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Reg,SrcType,SrcInput,SrcReg,SrcStatic,LookAndFeel',
  notes=['样本中 SrcType=Input 时只出现 SrcInput；SrcReg/SrcStatic 来自 pcl/schema，使用前需实测（D-07）。','SrcStatic 必须匹配目标寄存器类型（数值寄存器写整数；C-516）。'])
W('BitButton','f3-button','位按钮','f3-bitbutton.md',desc='点击翻转/设置寄存器中指定位（Mask）。',
  fields=base()+[F('Type','类型','number',value=2,group='数据'),F('Reg','寄存器','register-ref',req=True,group='数据'),F('Mask','位掩码','hex',value='0x1',group='数据')]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Type,Reg,Mask,LookAndFeel')
W('CheckBtn','f3-button','复选按钮','f3-checkbtn.md',desc='多状态复选按钮，点击将 Value 写入寄存器。',
  fields=base()+[F('Value','值','number',req=True,group='数据'),F('Reg','寄存器','register-ref',req=True,group='数据')]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Value,Reg,LookAndFeel')
W('InchingBtn','f3-button','点动按钮','f3-inchingbtn.md',desc='按下/松开发送数据，按住时按 Interval 周期发送脉冲数据。',
  fields=base()+[
    F('Down','按下数据','hex',req=True,value='A55A000482000E03',group='数据'),
    F('Interval','脉冲间隔','number',value=50,group='数据'),
    F('Pulse','脉冲数据','hex',status='schema',group='数据'),
    F('Up','抬起数据','hex',status='schema',group='数据'),
  ]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Down,Interval,Pulse,Up,LookAndFeel',
  notes=['样本只出现 Down 与 Interval；pcl Tag 还有 DataPulse/DataUp/PulseInterval（D-07）。'])
W('KeyBtn','f3-button','键码按钮','f3-keybtn.md',desc='发送键码（主要用于键盘）。',
  fields=base()+[F('Code','键码','hex',req=True,value='0x1B',group='数据')]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Code,LookAndFeel')
W('LinkBtn','f3-button','跳转按钮','f3-linkbtn.md',desc='页面跳转/发送数据：<Link><Ctrl><Target><Data>。',
  fields=base()+[
    F('Link','链接','struct',req=True,group='跳转',desc='子元素顺序：Ctrl(int)、Target(int)、Data(UserData；Type+Data)'),
    F('Ctrl','链接控制','number',xml='./Link/Ctrl',req=True,group='跳转'),
    F('Target','链接目标','page-ref',xml='./Link/Target',req=True,group='跳转'),
    F('Data','数据','userdata',xml='./Link/Data',group='跳转',desc='Bin: 父文本紧凑HEX + <Type>Bin</Type> + <Data>空格HEX</Data>'),
  ]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Link{Ctrl,Target,Data},LookAndFeel',
  constraints=['D-04'], notes=['pcl Tag 中还有 Link/Data1/Data2/LinkCtrl/LinkTarget；实际样本字段为 Link/Ctrl/Target/Data。'])
W('MenuBtn','f3-button','菜单按钮','f3-menubtn.md',desc='弹出/切换菜单（引用 <Menus> 中菜单 ID）。',
  fields=base()+[F('Menu','菜单','menu-ref',req=True,group='数据')]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Menu,LookAndFeel')
W('MenuItem','f3-button','菜单项','f3-menuitem.md',desc='菜单内部条目（选择值写入寄存器）。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,group='数据'),
    F('SrcType','源类型','enum',options=['Static','Reg','Input'],value='Static',group='数据'),
    F('SrcStatic','静态文本','text',cond='SrcType=Static',group='数据'),
    F('SrcReg','源寄存器','register-ref',status='schema',cond='SrcType=Reg',group='数据'),
  ]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Reg,SrcType,SrcReg,SrcStatic,LookAndFeel',
  notes=['样本 MenuItem 使用 Reg + SrcType + SrcStatic。','SrcStatic 是写入寄存器的值：数值寄存器（U8/U16）必须写整数（如 1/2/3，满足 Min/Max），不能写显示文案；显示文案放 LookAndFeel/*/Text/Label（C-516）。'])
W('SpinBtn','f3-button','步进按钮','f3-spinbtn.md',desc='点击使寄存器值增加/减少 Delta。',
  fields=base()+[F('Wrap','回绕','bool',value=False,group='数据'),F('Delta','增量','text',value='+1',group='数据',desc='样本出现 2、-2、+1；按字符串写入'),F('Reg','寄存器','register-ref',req=True,group='数据')]+lookfeel(),
  order='Locked,Name,ID,X,Y,Width,Height,Wrap,Delta,Reg,LookAndFeel')

# f4
W('Bar','f4-display','条形图','f4-bar.md',status='tbd',desc='条形/填充条显示（样本未出现；字段来自 pcl/schema）。',
  fields=base()+[
    F('RegFillColor','填充颜色寄存器','register-ref',status='schema',group='数据'),
    F('RegFillPos1','填充起点寄存器','register-ref',status='schema',group='数据'),
    F('RegFillPos2','填充终点寄存器','register-ref',status='schema',group='数据'),
    F('BkColor','背景色','color',status='schema',group='背景'),
    F('BkMode','背景模式','enum',options=['Trans','Color','Image'],status='schema',group='背景'),
    F('FillColor','填充颜色','color',status='schema',group='外观'),
    F('FillPos1','填充起点','text',status='schema',group='外观'),
    F('FillPos2','填充终点','text',status='schema',group='外观'),
    F('Horz','水平','bool',status='schema',group='外观'),
  ], order='TBD', constraints=['D-07'], notes=['pcl Tag: BkColor,BkMode,Horz,RegFillColor,RegFillPos1,RegFillPos2；历史 schema 还含 FillColor/FillPos1/FillPos2。'])
W('BitLamp','f4-display','位指示灯','f4-bitlamp.md',status='tbd',desc='按寄存器位显示亮/灭图片（样本未出现）。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,status='schema',group='数据'),
    F('AllBits','全部位','bool',status='schema',group='数据'),
    F('BitMask','位掩码','hex',status='schema',group='数据'),
    F('ImageOn','亮图','image-ref',status='schema',group='外观'),
    F('ImageOff','灭图','image-ref',status='schema',group='外观'),
  ], order='TBD', constraints=['D-07'], notes=['pcl Tag: AllBits,BitMask,ImageOff,ImageOn,Reg。'])
W('BitFieldMultiStatusLamp','f4-display','位域多状态灯','f4-bitfieldmultistatuslamp.md',status='tbd',desc='按寄存器位域值切换多张状态图（样本未出现）。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,status='schema',group='数据'),
    F('BitField','位域','number',status='schema',group='数据'),
    F('BmpIDBase','图像ID基址','number',status='schema',group='数据'),
  ], order='TBD', constraints=['D-06','D-07'])
W('Canvas','f4-display','画布','f4-canvas.md',status='tbd',desc='画布/曲线绘制区域（样本未出现）。',
  fields=base()+[F('Addr','地址','number',status='schema',group='数据')], order='TBD', constraints=['D-07'])
W('Image','f4-display','静态图片','f4-image.md',desc='显示一张静态图片；<File> 指向图像文件（Src）；File.ID 为独立引用 ID（建议≥8193），不得复用 <Images> 图片库 ID（C-517）。',
  fields=base()+[F('File','图片','image-ref',group='外观',desc='结构：<ID>/<Checked>/<Src>；可为空 <File />')],
  order='Locked,Name,ID,X,Y,Width,Height,File')
W('ImageDyn','f4-display','动态图片','f4-imagedyn.md',desc='按寄存器值从 IDBase 起的连续图片 ID 中选择显示。',
  fields=base()+[F('Reg','寄存器','register-ref',req=True,group='数据'),F('IDBase','图像ID基址','number',req=True,group='数据')],
  order='Locked,Name,ID,X,Y,Width,Height,Reg,IDBase', constraints=['D-06'])
W('ImageSwipe','f4-display','滑动图片','f4-imageswipe.md',status='tbd',desc='按寄存器值滑动切换图片（样本未出现）。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,status='schema',group='数据'),
    F('IDBase','图像ID基址','number',status='schema',group='数据'),
    F('SwipeMode','滑动方向','enum',options=['Horz','Vert'],status='schema',group='外观'),
    F('Distance','滑动距离','number',status='schema',group='外观'),
  ], order='TBD', constraints=['D-06','D-07'])
W('Pointer','f4-display','指针/仪表','f4-pointer.md',desc='按寄存器值旋转指针图片（仪表盘）。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,group='数据'),
    F('PointerWidth','指针宽度','number',req=True,group='指针'),
    F('PointerHeight','指针高度','number',req=True,group='指针'),
    F('PointerLocationX','指针位置X','number',req=True,group='指针'),
    F('PointerLocationY','指针位置Y','number',req=True,group='指针'),
    F('PointerRotationX','旋转中心X','number',req=True,group='指针'),
    F('PointerRotationY','旋转中心Y','number',req=True,group='指针'),
    F('Step','步进','decimal',req=True,group='指针'),
    F('MinAngle','最小角度','decimal',req=True,group='指针'),
    F('MaxAngle','最大角度','decimal',req=True,group='指针'),
    F('PointerImage','指针图像','image-ref',req=True,group='外观'),
  ], order='Locked,Name,ID,X,Y,Width,Height,Reg,PointerWidth,PointerHeight,PointerLocationX,PointerLocationY,PointerRotationX,PointerRotationY,Step,MinAngle,MaxAngle,PointerImage')
W('Progress','f4-display','进度条','f4-progress.md',desc='按寄存器值显示百分比进度条。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,group='数据'),
    F('Direction','方向','enum',options=['L2R','R2L','T2B','B2T'],value='L2R',group='外观'),
    F('FgMode','前景模式','number',value=1,group='外观'),
    F('FgColor','前景色','color',value='0xFF00FF00',group='外观'),
    F('BkMode','背景模式','number',value=0,group='背景',desc='样本 0/1；与文本 BkMode 枚举不同'),
    F('BkColor','背景色','color',group='背景'),
    F('Text','文本','struct',group='文本',desc='PercentMode,ShowPercent,Precision,Font,Color,Pos；可为空'),
  ], order='Locked,Name,ID,X,Y,Width,Height,Reg,Direction,FgMode,FgColor,BkMode,BkColor,Text')
W('Slider','f4-display','滑块','f4-slider.md',status='tbd',desc='滑块拖动写寄存器（样本未出现；结构来自 pcl/schema）。',
  fields=base()+[
    F('RegPos','位置寄存器','register-ref',req=True,status='schema',group='数据'),
    F('Steps','步数','number',status='schema',group='数据'),
    F('Horz','水平','bool',status='schema',group='外观'),
    F('Touch','触摸','enum',options=['thumb','disabled'],status='schema',group='触摸'),
    F('Notification','通知','enum',options=['dragmove','dragover','thumb','disabled'],status='schema',group='触摸'),
    F('Bk','背景','struct',status='schema',group='外观',desc='Mode(1|2),Color,Image'),
    F('Thumb','滑块','struct',status='schema',group='外观',desc='x,y,Width,Height,Image'),
    F('Ticks','刻度','struct',status='schema',group='外观',desc='Type(direction|rb|both|disabled),Distance,Color,ShowNum,Font'),
  ], order='TBD', constraints=['D-03','D-07'])
W('TrendChart','f4-display','趋势图','f4-trendchart.md',desc='多通道趋势曲线；Channels 下每个 Channel 有 id/Color/RegOffsetX/Y/RegMultiplierX/Y。',
  fields=base()+[
    F('Direction','方向','enum',options=['L2R','R2L','T2B','B2T'],value='L2R',group='曲线'),
    F('SampleDepth','采样深度','number',value=16,group='曲线'),
    F('SampleCount','采样点数','number',value=300,group='曲线'),
    F('RegChannelSel','通道选择寄存器','register-ref',value=-1,group='数据'),
    F('Channels','通道列表','struct',group='通道',desc='Channels/Channel*: id,Color,RegOffsetX,RegOffsetY,RegMultiplierX,RegMultiplierY'),
  ], order='Locked,Name,ID,X,Y,Width,Height,Direction,SampleDepth,SampleCount,RegChannelSel,Channels', constraints=['D-06'],
  notes=['样本中 Channels 可出现多个 Channel，且存在重复 id 的通道（0/1 交替）；生成时按实际需求构建，注意多通道增删/校验尚未与 PC 完全对齐。'])
W('Timer1','f4-display','定时器','f4-timer1.md',desc='周期定时修改寄存器值（Interval ms）。',
  fields=base()+[
    F('Reg','寄存器','register-ref',req=True,group='数据'),
    F('Interval','间隔','number',req=True,value=1000,group='数据'),
    F('Loop','循环','number',value=-1,group='数据'),
    F('Wrap','回绕','bool',value=True,group='数据'),
    F('Value','值','number',value='+1',group='数据',desc='样本含 +1、1、-17'),
    F('Disabled','禁用','bool',value=False,group='数据'),
  ], order='Locked,Name,ID,X,Y,Width,Height,Reg,Interval,Loop,Wrap,Value,Disabled')

# f5 unsupported
W('Animation','f5-unsupported','动画','f5-animation.md',status='tbd',accept=False,desc='本版不支持（[D-01]）；字段未记录。',fields=[],order='TBD',constraints=['D-01'])
W('Touch','f5-unsupported','触摸','f5-touch.md',status='tbd',accept=False,desc='本版不支持（[D-01]）；字段未记录。',fields=[],order='TBD',constraints=['D-01'])

# ---------- load models ----------
models=[]
for f in sorted(glob.glob(os.path.join(SUITE,'models','*.xml'))):
    s=open(f,encoding='utf-8-sig').read()
    for m in re.finditer(r'<Model ID="([^"]+)" Series="([^"]*)">(.*?)</Model>', s, re.S):
        body=m.group(3)
        hz=re.search(r'<HorzRes>(\d+)</HorzRes>',body); vt=re.search(r'<VertRes>(\d+)</VertRes>',body)
        pf=re.search(r'<PixelFormat>([^<]+)</PixelFormat>',body)
        if hz and vt:
            models.append(OrderedDict(id=m.group(1), series=m.group(2), w=int(hz.group(1)), h=int(vt.group(1)), pixelFormat=pf.group(1) if pf else ''))

# ---------- load sample XMLs & field order ----------
sample_by_type={}; fields_seen={}
def clean(e):
    if e.text and not e.text.strip(): e.text=None
    for c in e: clean(c)
    if e.tail and not e.tail.strip(): e.tail=None
for p in SAMPLES:
    if not os.path.exists(p): continue
    r=ET.parse(p).getroot()
    for it in r.findall('./Pages/Page/Items/Item')+r.findall('./Keyboards/Keyboard/Items/Item')+r.findall('./Menus/Menu/Items/Item'):
        t=it.attrib.get('Type'); fields_seen.setdefault(t,Counter())
        for c in it: fields_seen[t][c.tag]+=1
        if t not in sample_by_type:
            # deep copy
            import copy
            it2=copy.deepcopy(it); clean(it2); ET.indent(it2, space='  ')
            sample_by_type[t]=ET.tostring(it2, encoding='unicode').strip()
            if len(sample_by_type[t])>2600:
                sample_by_type[t]=sample_by_type[t][:2600]+'\n  <!-- ...（已截断，完整见样本工程） -->'

# ---------- extract constraints ids ----------
cids=[]
for line in open(os.path.join(ROOT,'03-constraints.md'),encoding='utf-8'):
    m=re.match(r'- \*\*\[(C-\d+)\]\*\* (.+)$', line.strip())
    if m:
        body=m.group(2).strip(); src=''
        mm=re.search(r'`([^`]*)`\s*$', body)
        if mm:
            src=mm.group(1); body=body[:mm.start()].rstrip()
        cids.append({'id':m.group(1),'title':body[:160],'source':src})

# ---------- knowledge json ----------
def json_field(f):
    d=OrderedDict()
    for k in ['NAME','CAPTION','CTYPE','XML','REQUIRED','OPTIONS','ENUMS','VALUE','STATUS','GROUP','CONDITION','DESC']:
        if k in f and f[k] not in (None,''):
            d[k]=f[k]
    return d

types_meta=[]
templates=OrderedDict()
for t,w in WIDGETS.items():
    docname=w['doc'].replace('.md','.md')
    types_meta.append(OrderedDict(type=t,family=w['family'],caption=w['caption'],status=w['status'],accept=w['accept'],doc='09-widgets/'+w['doc']))
    templates[t]=OrderedDict(status=w['status'],accept=w['accept'],family=w['family'],caption=w['caption'],doc='09-widgets/'+w['doc'],order=w['order'],
                             fields=[json_field(f) for f in w['fields']])

knowledge=OrderedDict()
knowledge['version']='1.0.0'
knowledge['suite']='visual_ocm_release_v35(2025_01_07)'
knowledge['projectFormat']={'rootTag':'Project','verMajor':'3','verMinor':'5','encoding':'UTF-8','directory':['project.ocmprj','images/','config/initparams.xml','config/sysregs.xml','fonts/'],'optionalDirectory':['output/']}
knowledge['sources']=['3 real .ocmprj samples (T500-5D 82p, jinpeng 20p, monitor 54p)','suite models/*.xml, fonts/, keyboards_pinyin/, configs/helper.ocmfav','reverse engineering of builder.exe/buildext.dll/mfg.exe/firmware.exe/rup.exe']
knowledge['models']=models
knowledge['types']=types_meta
knowledge['registers']={'types':['U8','U16','STR'],'fields':['Addr','Name','Comment','Readable','Writable','Notify','Type','Min','Max','Ini','LCID'],'strRequiresLcid':True,'sysregs_range_sample':'0xFF00-0xFF19','address_note':'sample project regs 0-655; custom regs avoid 0xFF00+ (TBD)'}
knowledge['staticValueRule']={'constraint':'C-516','numericRegisterTypes':['U8','U16'],'numericMustBeIntegerInRange':True,'displayTextLocation':'LookAndFeel/*/Text/Label'}
knowledge['protocol']=OrderedDict([
 ('ocmFrame',{'header':'A5 5A','len':'u16 BE = 1 + params.length','body':'cmd(1B) + params','sample':'A5 5A 00 04 82 00 01 05','cmd':{'set_page':'0x80','write_reg':'0x81','query':'0x82','read_reg':'0x83','touch_config':'0x85','curve_data':'0x90'},'crc_ack':'controlled by config/initparams.xml [Comm] CmdCRC/CmdACK/CmdHdr/CmdVarLE'}),
 ('rup',{'frame':'A5 5A | len_be16 | payload | crc16_be','len':'payload.length + 2','crc16':'Modbus poly 0xA001 init 0xFFFF over payload','crc32':'standard CRC32 big-endian','baud':'115200 default (230400/460800/921600)'}),
 ('firmwareSerial',{'handshake':{'tx':'A5 5A 00 09 80 FF 00 75 70 64 61 74 65','rx':'C3 3C A5 5A'},'header':'A5 5A 3C C3 | size_be32 | crc32_be32','ack':['0xFC']}),
 ('usb',{'vid':'0x0ADC','pid':'0x0021','note':'CProjUsb; protocol not implemented (TBD)'}),
 ('ocmfw',{'headerSize':256,'magic':'OCM.FWU\\0','size':'u32 LE at +0x08 = firmware length','md5':'16 bytes at +0x0c over firmware','model':'ASCII at +0x1c, 0x48 bytes','note':'ASCII/latin1 at +0x80, 0x80 bytes','data':'+0x100'}),
])
knowledge['commonFields']=OrderedDict([
 ('prefix_order','Locked,Name,ID,X,Y,Width,Height (Line: ID,Locked,X1,Y1,X2,Y2,Color)'),
 ('types',{'int':'decimal integer','bool':'true/false lowercase','color':'0xAARRGGBB','hex':'0x-prefixed','enum':'fixed strings','struct':'child elements','image-ref':'{ID,Checked,Src}'}),
 ('textFields',[json_field(f) for f in text_fields(with_text=True)]),
 ('lookAndFeel','Optional; <LookAndFeel /> or Normal/Pressed -> Image(ref) + Text(Label, Padding, Effect Class=".solid"{Vertical,RightToLeft,Align,Font{Size,Style,Unit,Family},Color})'),
 ('regRequiredTypes',['Input','ImageDyn','ImageSwipe','Progress','Slider','Pointer','BitLamp','BitFieldMultiStatusLamp','BitButton','CheckBtn','Timer1','SpinBtn','AssignBtn','MenuItem','Canvas','Bar','QRCode','TextScrolling']),
])
knowledge['constraints']=cids
knowledge['discrepancies']=[
 {'id':'D-01','title':'Animation/Touch not supported by this version'},
 {'id':'D-02','title':'Page Bk Image/ColorReg/ImageReg unverified'},
 {'id':'D-03','title':'Slider full XML structure unverified'},
 {'id':'D-04','title':'LinkBtn field naming (Link/Data vs Data1/Data2)'},
 {'id':'D-05','title':'LookAndFeel Class/Style details unverified'},
 {'id':'D-06','title':'dynamic image IDBase rules unverified'},
 {'id':'D-07','title':'widgets only present in schema/reverse engineering, not samples'},
 {'id':'D-08','title':'firmver.exe USB layer not implemented'},
 {'id':'D-09','title':'uploader.exe USB protocol not recovered'},
 {'id':'D-10','title':'firmware.exe erase/write/verify commands not implemented'},
 {'id':'D-11','title':'RUP not verified on real device'},
 {'id':'D-12','title':'no physical device tests'},
 {'id':'D-13','title':'no tested upper limits for pages/items/IDs/strings'},
 {'id':'D-14','title':'KbInput/KbLimits semantics unverified'},
 {'id':'D-15','title':'TextScrolling fields/behavior unverified'},
 {'id':'D-16','title':'image formats/JPEG path unverified'},
 {'id':'D-17','title':'sysregs vs project regs address space unverified'},
 {'id':'D-18','title':'PC property panel parity not 100%'},
]
# ---------- default fonts (assets/fonts) ----------
fonts_meta=[]
font_dir=os.path.join(ROOT,'assets','fonts')
font_xml=os.path.join(font_dir,'fonts.xml')
if os.path.exists(font_xml):
    fr=ET.parse(font_xml).getroot()
    for f in fr.findall('Font'):
        item=OrderedDict()
        item['id']=int(f.findtext('ID'))
        item['name']=f.findtext('Name') or ''
        item['type']=f.findtext('Type') or ''
        item['height']=int(f.findtext('Height') or 0)
        item['checked']=(f.findtext('Checked') or '').lower()=='true'
        item['sbcFile']=f.findtext('SBCFile') or ''
        if f.findtext('MBCFile'): item['mbcFile']=f.findtext('MBCFile')
        fonts_meta.append(item)
knowledge['fonts']=OrderedDict([
    ('useOnlyChecked',True),
    ('assetsPath','assets/fonts/'),
    ('projectPath','fonts/'),
    ('count',len(fonts_meta)),
    ('defaultChecked',[x['id'] for x in fonts_meta if x['checked']]),
    ('required',True),
    ('constraint','C-707'),
    ('items',fonts_meta),
])
# ---------- default config (assets/config) ----------
cfg_meta=OrderedDict()
cfg_dir=os.path.join(ROOT,'assets','config')
cfg_meta['assetsPath']='assets/config/'
cfg_meta['projectPath']='config/'
cfg_meta['files']=['initparams.xml','sysregs.xml']
cfg_meta['required']=True
cfg_meta['constraint']='C-807'
cfg_meta['sourceModel']='OCM800480T500-5D'
cfg_meta['note']='Default template from T500-5D sample; other models may need different CurveBuf/sysregs (TBD).'
if os.path.exists(os.path.join(cfg_dir,'sysregs.xml')):
    sr=ET.parse(os.path.join(cfg_dir,'sysregs.xml')).getroot()
    regs=sr.findall('.//Reg')
    cfg_meta['sysregsCount']=len(regs)
    cfg_meta['sysregsFirstAddr']=int(regs[0].findtext('Addr')) if regs else None
    cfg_meta['sysregsLastAddr']=int(regs[-1].findtext('Addr')) if regs else None
if os.path.exists(os.path.join(cfg_dir,'initparams.xml')):
    ir=ET.parse(os.path.join(cfg_dir,'initparams.xml')).getroot()
    buf=ir.find('CurveBuf')
    if buf is not None:
        cfg_meta['curveBuf']=[int(e.text) for e in buf]
knowledge['config']=cfg_meta

knowledge['packaging']=OrderedDict([
    ('requiredDirs',['output/','images/','fonts/','config/']),
    ('outputDirRequired',True),
    ('zipRules',['include directory entry output/ (empty allowed) or placeholder file','non-ASCII filenames require UTF-8 flag; prefer ASCII names','default package excludes tools/ and preview/','constraints: C-808, C-809']),
])
# ---------- image policy ----------
theme_dir=os.path.join(ROOT,'assets','themes')
theme_files=[]
if os.path.isdir(theme_dir):
    for dp,dn,fn in os.walk(theme_dir):
        for x in fn:
            if x.lower().endswith(('.png','.bmp')): theme_files.append(os.path.relpath(os.path.join(dp,x),theme_dir))
knowledge['imagePolicy']=OrderedDict([
    ('requireImageByDefault',True),
    ('constraints',['C-710','C-711','C-712','C-713','C-714','C-715']),
    ('priorities',['user-provided','ai-image-generation','programmatic-drawing','assets/themes']),
    ('realControlsMustBeReal',True),
    ('parameterControlTypes',sorted(PARAM_TYPES)),
    ('forbiddenReplacements',{'Input':'Image/ImageDyn/Text','SpinBtn':'Image/ImageDyn','CheckBtn':'Image/ImageDyn','BitButton':'Image/ImageDyn','Slider':'Image/ImageDyn','Progress':'Image/ImageDyn','Timer1':'Image/ImageDyn','LinkBtn':'Image/ImageDyn','MenuBtn':'Image/ImageDyn','MenuItem':'Image/ImageDyn'}),
    ('allowedImageUses',['background','panel/card background','icon/illustration','LookAndFeel Normal/Pressed image','static Image/ImageDyn display']),
    ('forbidTextInImages',True),
    ('themesPath','assets/themes/'),
    ('themesCount',len(theme_files)),
    ('imageControlFileIdMin',8193),
    ('allImageRefsMinId',8193),
    ('lookAndFeelImageMinId',8193),
    ('fileIdMustNotEqualLibraryId',True),
])
# ---------- z-order metadata ----------
knowledge['zOrder']=OrderedDict([
    ('direction','first-is-top'),
    ('rule','<Items> order = draw/hit order: earlier item is on top/front; later items are lower/background. Opposite of VisualHMI.'),
    ('sampleEvidence','T500 sample: full-page background images are last; background shapes usually come after foreground controls.'),
    ('stableSort',True),
    ('fullPageImage',{'minWidthRatio':0.8,'minHeightRatio':0.8,'mustBeLast':True}),
    ('layers',[
        {'rank':0,'name':'overlay','caption':'弹窗/报警浮层（人工指定，最前）','types':[]},
        {'rank':1,'name':'interactive','caption':'交互/动态控件','types':['Input','SpinBtn','CheckBtn','BitButton','LinkBtn','MenuBtn','MenuItem','Slider','Pointer','Progress','Timer1','InchingBtn','AssignBtn','KeyBtn','TrendChart','Bar','BitLamp','BitFieldMultiStatusLamp','Canvas','QRCode','TextScrolling','ImageSwipe','KbInput','KbLimits']},
        {'rank':2,'name':'text','caption':'文本/时钟','types':['Text','Clock']},
        {'rank':3,'name':'image','caption':'图标/装饰图片（非全屏）','types':['Image','ImageDyn']},
        {'rank':4,'name':'shape','caption':'面板/形状','types':['Rect','RoundRect','Ellipse','Line']},
        {'rank':5,'name':'page-background','caption':'全屏背景图（必须最后）','types':['Image']},
    ]),
    ('constraints',['C-520','C-521','C-522','C-523']),
])
knowledge['alignmentPolicy']=OrderedDict([
    ('required',True),
    ('constraint','C-515'),
    ('topLevelTypes',['Text','Input','Clock','KbInput','KbLimits','TextScrolling']),
    ('topLevelAllowed',['TopLeft','TopCenter','TopRight']),
    ('lookAndFeelTypes',['AssignBtn','BitButton','CheckBtn','InchingBtn','KeyBtn','LinkBtn','MenuBtn','MenuItem','SpinBtn']),
    ('lookAndFeelAllowed',['Center','MiddleLeft','TopCenter','BottomCenter','TopLeft','TopRight','MiddleCenter','BottomLeft','BottomRight']),
    ('guidance',{
        'Text':{'default':'TopLeft','label':'TopLeft','title':'TopCenter','rightStatus':'TopRight'},
        'Input':{'default':'TopCenter','number':'TopCenter','text':'TopLeft','rightAligned':'TopRight'},
        'Clock':{'default':'TopRight'},
        'LookAndFeel':{'button':'Center','menuItem':'MiddleLeft','fallback':'Center'},
        'Progress':{'textPos':'Center|Follow (non-empty if Text present)'}
    }),
    ('allowEmpty',False),
])
knowledge['lookAndFeelPolicy']=OrderedDict([
    ('textRequiresSameStateImage',True),
    ('textOnlyVisibleInEditorOnly',True),
    ('constraints',['C-524','C-525']),
    ('verifiedBy','Simulator: text-only LookAndFeel label invisible; separate Text / Image+Text visible'),
    ('safeAlternatives',['separate Text control with bitmap Font 15/16/17','provide LookAndFeel Normal+Pressed Image (id>=8193) and keep Text']),
])
knowledge['templates']=templates

with open(os.path.join(ROOT,'ocm-knowledge.json'),'w',encoding='utf-8') as f:
    json.dump(knowledge,f,ensure_ascii=False,indent=2)

# ---------- widget docs ----------
def md_table_field(f, idx):
    opt=''
    if f.get('OPTIONS'):
        opt=' / '.join(f['OPTIONS'])
    elif f.get('VALUE') is not None:
        v=f['VALUE']
        opt=('true' if v else 'false') if isinstance(v,bool) else str(v)
    extra=[]
    if f.get('CONDITION'): extra.append('条件: '+f['CONDITION'])
    if f.get('DESC'): extra.append(f['DESC'])
    cap=f.get('CAPTION','')
    name='`'+f['NAME']+'`'
    return '| %d | %s | %s | `%s` | %s | %s | %s |' % (idx, name, cap, f.get('CTYPE',''), '是' if f.get('REQUIRED') else '否', opt or '-', '；'.join(extra) or '-')

fam_names={'f1-basic':'基础图形（f1-basic）','f2-text':'文本（f2-text）','f3-button':'按钮（f3-button）','f4-display':'显示（f4-display）','f5-unsupported':'不支持的旧类型（f5-unsupported）'}
for t,w in WIDGETS.items():
    lines=[]
    lines.append('# %s · %s' % (t, w['caption']))
    lines.append('')
    lines.append('> 家族：%s ｜ 状态：**%s** ｜ AI 可生成：**%s**' % (fam_names.get(w['family'],w['family']), w['status'], '是' if w['accept'] else '否'))
    lines.append('> 先读 `03-constraints.md`（`[C-50x]`）与 `08-widgets-common.md`。')
    lines.append('')
    lines.append('## 说明')
    lines.append('')
    lines.append(w['desc'])
    lines.append('')
    if t in PARAM_TYPES:
        lines.append('> 参数/交互控件约束：必须使用本真实控件，不得用图片代替（`[C-712]`）。')
        lines.append('')
    if any(f['NAME']=='LookAndFeel' for f in w['fields']):
        lines.append('> 对齐约束：`LookAndFeel/Normal|Pressed/Text/Effect/Align` 若存在 Text/Effect，必须写非空值（普通按钮 `Center`，菜单项 `MiddleLeft`；`[C-515]`）。')
        lines.append('>')
        lines.append('> **可见性约束（`[C-524]`）**： `LookAndFeel/*/Text` 只有在同一状态存在 `LookAndFeel/*/Image` 时才会在演示/设备模式显示；无图像皮肤的纯文本 LookAndFeel 在编辑模式可见、演示模式会消失。请改用独立 `Text` 控件（位图字体 15/16/17）叠加，或为 Normal+Pressed 提供图片皮肤。')
        lines.append('')
    if w['constraints']:
        lines.append('相关差异/未验证项：' + '、'.join('[%s]'%c for c in w['constraints']) + '（见 `21-discrepancies.md`）。')
        lines.append('')
    if not w['fields']:
        lines.append('## 字段')
        lines.append('')
        lines.append('本版不支持该类型（`[D-01]`），未记录字段；**不要生成**。')
        lines.append('')
        lines.append('## 替代建议')
        lines.append('')
        lines.append('- `Animation`：按帧静态图片 + `ImageDyn`/`Timer1` 组合（需实测）；')
        lines.append('- `Touch`：使用按钮/滑块等带触摸语义的控件（需实测）。')
        lines.append('')
    else:
        # required fields
        reqs=[f['NAME'] for f in w['fields'] if f.get('REQUIRED')]
        lines.append('## 必填字段')
        lines.append('')
        lines.append('、'.join('`%s`'%r for r in reqs))
        lines.append('')
        lines.append('## 字段表（按 XML 顺序）')
        lines.append('')
        lines.append('| # | 字段 | 中文 | 类型 | 必填 | 默认/枚举 | 说明 |')
        lines.append('|---|---|---|---|---|---|---|')
        for i,f in enumerate(w['fields'],1):
            lines.append(md_table_field(f,i))
        lines.append('')
        lines.append('## XML 字段顺序')
        lines.append('')
        lines.append('```text')
        if w['order'] and w['order'] != 'TBD':
            lines.append(w['order'])
        else:
            names=[f['NAME'] for f in w['fields'] if '<' not in f['NAME']]
            lines.append(','.join(names))
            lines.append('')
            lines.append('# 未验证：以上顺序按字段表推导（非样本实测），见 [D-07]')
        lines.append('```')
        lines.append('')
        lines.append('## 示例 XML')
        lines.append('')
        lines.append('```xml')
        sx=sample_by_type.get(t)
        if sx:
            lines.append(sx)
            lines.append('')
            lines.append('<!-- 以上为真实样本（已去除无关缩进）；完整字段出现次数见样本工程 -->')
        else:
            # schema-derived skeleton
            lines.append('<Item Type="%s">' % t)
            for f in w['fields']:
                nm=f['NAME']; ct=f.get('CTYPE','text')
                if ct in ('struct','image-ref','userdata'):
                    continue
                val=f.get('VALUE')
                if val is None:
                    val={'bool':'false','number':'0','decimal':'0.000000000000000000000000','color':'0xFF000000','enum':(f.get('OPTIONS') or [''])[0],'hex':'0x0'}.get(ct,'')
                lines.append('  <%s>%s</%s>' % (nm,val,nm))
            lines.append('</Item>')
            lines.append('')
            lines.append('<!-- 该示例为按字段表生成的骨架，不是真实样本；字段/顺序需按 [D-07] 实测验证 -->')
        lines.append('```')
        lines.append('')
        if w['notes']:
            lines.append('## 注意')
            lines.append('')
            for n in w['notes']:
                lines.append('- '+n)
            lines.append('')
        lines.append('## 关联')
        lines.append('')
        lines.append('- 公共字段与外观：`08-widgets-common.md`')
        lines.append('- 页面/寄存器：`07-screens.md`、`06-protocol.md`')
        lines.append('- 字段元数据：`ocm-knowledge.json` → `templates.%s`' % t)
        lines.append('')
    with open(os.path.join(ROOT,'09-widgets',w['doc']),'w',encoding='utf-8') as f:
        f.write('\n'.join(lines))

# overview
ov=['# 09 · 控件文档索引','','> 每个文件对应一个 `Item Type`。先读 `03-constraints.md` 与 `08-widgets-common.md`。','','| 家族 | Type | 中文 | 状态 | 可用 |','|---|---|---|---|---|']
for t,w in WIDGETS.items():
    ov.append('| %s | `%s` | %s | %s | %s |' % (w['family'],t,w['caption'],w['status'],'✅' if w['accept'] else '❌'))
ov += ['','## 状态说明','','- **verified**：真实样本中存在完整 XML，可对照。','- **tbd**：字段来自 `pcl.dll` Tag 导出或 Web schema，样本未覆盖；生成前后都需验证。','','## 按家族文件','']
visited=[]
for t,w in WIDGETS.items():
    if w['family'] in visited: continue
    visited.append(w['family'])
    names=['[%s](%s)'%(x['caption'],x['doc']) for x in WIDGETS.values() if x['family']==w['family']]
    ov.append('- **%s**：%s' % (fam_names.get(w['family'],w['family']), '、'.join(names)))
ov.append('')
open(os.path.join(ROOT,'09-widgets','README.md'),'w',encoding='utf-8').write('\n'.join(ov))

print('models',len(models),'widgets',len(WIDGETS),'constraints',len(cids),'samples',list(sample_by_type))
