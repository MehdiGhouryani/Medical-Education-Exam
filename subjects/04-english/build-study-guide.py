#!/usr/bin/env python3
"""Build a searchable RTL PDF with native Pango/Cairo shaping.
Dependencies: python3-gi, python3-cairo, gir1.2-pango-1.0, fonts-noto-core.
Run with system Python: /usr/bin/python3 build-study-guide.py
Optional arguments: Markdown source path, PDF destination path.
"""
from pathlib import Path
import html, re, sys, math
import cairo, gi
import ctypes
from ctypes.util import find_library
gi.require_version("Pango","1.0")
gi.require_version("PangoCairo","1.0")
from gi.repository import Pango,PangoCairo
# Pango is used through GI; the draw call uses C API to avoid requiring
# the optional GI Cairo bridge on minimal environments.
_pangocairo=ctypes.CDLL(find_library("pangocairo-1.0"))
_pangocairo.pango_cairo_show_layout.argtypes=[ctypes.c_void_p,ctypes.c_void_p]
_pangocairo.pango_cairo_show_layout.restype=None
_capsule=ctypes.pythonapi.PyCapsule_GetPointer
_capsule.argtypes=[ctypes.py_object,ctypes.c_char_p]
_capsule.restype=ctypes.c_void_p
class _PyCairoContext(ctypes.Structure):
    _fields_=[("refcnt",ctypes.c_ssize_t),("type",ctypes.c_void_p),("ctx",ctypes.c_void_p)]
def show_layout(context,lay):
    _pangocairo.pango_cairo_show_layout(_PyCairoContext.from_address(id(context)).ctx,_capsule(lay.__gpointer__,None))


root=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else root/'study-guide-1406.md'
out=Path(sys.argv[2]) if len(sys.argv)>2 else root/'study-guide-1406.pdf'
pages=src.read_text(encoding='utf-8').strip().split('<!-- PAGE -->')
W,H=595.28,841.89
L,R=48,W-48
INK='#1c2936'; TEAL='#0c4e59'; MUTED='#46636b'; PALE='#e2eeed'; RULE='#bfd3d3'
labels={'intro':'فهرست','vocab':'واژگان سنوات','skills':'مهارت زبان','practice':'آزمون تألیفی','answers':'پاسخ تشریحی','refs':'منابع'}
fa=lambda x:str(x).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
surface=cairo.PDFSurface(str(out),W,H)
surface.set_metadata(cairo.PDF_METADATA_TITLE,'زبان عمومی انگلیسی — مطالعه کنکور ۱۴۰۶')
surface.set_metadata(cairo.PDF_METADATA_SUBJECT,'درسنامه تألیفی و تمرین')
cr=cairo.Context(surface)
# Pango determines Arabic shaping and Unicode bidirectional order.
def color(hex):
    cr.set_source_rgb(*(int(hex[i:i+2],16)/255 for i in (1,3,5)))
def rect(x,y,w,h,fill):
    color(fill);cr.rectangle(x,y,w,h);cr.fill()
def line(x,y,x2,y2,stroke=RULE):
    color(stroke);cr.set_line_width(.65);cr.move_to(x,y);cr.line_to(x2,y2);cr.stroke()
link_re=re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
def markup(s):
    # Strip HTML wrappers only for formula boxes. Escape all plain markup.
    s=s.strip()
    s=html.escape(s,quote=False)
    s=link_re.sub(lambda m:f'<span foreground="#17696d" underline="single">{m.group(1)}</span>',s)
    s=re.sub(r'\*\*(.*?)\*\*',r'<span weight="bold" foreground="#153f4d">\1</span>',s)
    s=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',s)
    s=re.sub(r'`([^`]+)`',r'\1',s)
    return s
def layout(s,w,size=11.2,bold=False,ltr=False,raw=False):
    ctx=PangoCairo.FontMap.get_default().create_context()
    lay=Pango.Layout.new(ctx)
    ctx.set_base_dir(Pango.Direction.LTR if ltr else Pango.Direction.RTL)
    PangoCairo.context_set_resolution(ctx,72)
    lay.set_auto_dir(False)
    lay.set_width(int(w*Pango.SCALE))
    lay.set_wrap(Pango.WrapMode.WORD_CHAR)
    lay.set_alignment(Pango.Alignment.LEFT if ltr else Pango.Alignment.RIGHT)
    font=Pango.FontDescription("Noto Sans" if ltr else "Noto Sans Arabic")
    font.set_absolute_size(size*Pango.SCALE)
    if bold: font.set_weight(Pango.Weight.BOLD)
    lay.set_font_description(font)
    lay.set_spacing(int(size*.14*Pango.SCALE))
    lay.set_markup(html.escape(s) if raw else markup(s),-1)
    return lay
def is_english(s):
    return bool(re.search(r"[A-Za-z]",s)) and not bool(re.search(r"[\u0600-\u06ff]",s))
def height(lay):
    return lay.get_extents()[1].height/Pango.SCALE
def draw(lay,x,y,col=INK):
    color(col);cr.move_to(x,y);show_layout(cr,lay)
def paragraph(s,x,y,w,size=11.2,bold=False,col=INK,ltr=False,gap=5):
    lay=layout(s,w,size,bold,ltr)
    h=height(lay)
    links=link_re.findall(s)
    # For single-link blocks, link the whole visible paragraph; no invented targets.
    attr=None
    if len(links)==1:
        target=links[0][1]
        attr=f"dest='{target[1:]}'" if target.startswith('#') else f"uri='{target}'"
    if attr: cr.tag_begin(cairo.TAG_LINK,attr)
    draw(lay,x,y,col)
    if attr: cr.tag_end(cairo.TAG_LINK)
    return y+h+gap
# Visual vocabulary tables: right-to-left columns, dedicated illustration and stable row sizing.
_figure_cache={}
def visual_table(rows,y,size):
    family=rows[0][1]=='فعل یا ریشه'
    total=R-L
    widths=[50,133,152,total-50-133-152] if family else [84,136,127,total-84-136-127]
    for i,r in enumerate(rows):
        if len(r)!=4: raise ValueError(f"Bad vocabulary row: {r}")
        if i==0:
            lays=[layout(c,w-10,size-.6,True,ltr=is_english(c)) for c,w in zip(r,widths)]
            rh=max(height(x) for x in lays)+9
            rect(L,y,total,rh,PALE)
            x=R
            for la,w in zip(lays,widths):
                x-=w;draw(la,x+5,y+4,TEAL)
            line(L,y+rh,R,y+rh);y+=rh;continue
        m=re.fullmatch(r'!\[([^\]]+)\]\((figures/[^)]+\.png)\)',r[0])
        if not m:raise ValueError(f"Missing image for {r[1]}")
        name=m[2]
        if name not in _figure_cache:
            _figure_cache[name]=cairo.ImageSurface.create_from_png(str(src.parent/name))
        im=_figure_cache[name];iw=widths[0]-10;ih=iw*im.get_height()/im.get_width()
        lays=[layout(c,w-10,size-.45,bold=(j==0),ltr=is_english(c)) for j,(c,w) in enumerate(zip(r[1:],widths[1:]))]
        rh=max(ih,max(height(la) for la in lays))+(4 if family else 6)
        rect(L,y,total,rh,'#f5f8f8' if i%2==0 else '#ffffff')
        x=R-widths[0]+5;iy=y+(rh-ih)/2
        cr.save();cr.translate(x,iy);cr.scale(iw/im.get_width(),ih/im.get_height());cr.set_source_surface(im,0,0);cr.paint();cr.restore()
        x=R-widths[0]
        for la,w in zip(lays,widths[1:]):
            x-=w;draw(la,x+5,y+(rh-height(la))/2,INK)
        line(L,y+rh,R,y+rh);y+=rh
    return y+8
def table(block,y,size):
    rows=[[c.strip() for c in r.strip().strip('|').split('|')] for r in block.splitlines() if r.strip()]
    rows=[r for r in rows if not all(re.fullmatch(r'[:\- ]+',c) for c in r)]
    if rows[0][0]=='تصویر':return visual_table(rows,y,size)
    n=len(rows[0]); total=R-L
    weights=[max(12,min(65,max(len(link_re.sub(r'\1',r[j])) for r in rows if j<len(r)))) for j in range(n)]
    if n==2: weights=[min(40,weights[0]),max(30,weights[1])]
    if n==3 and rows[0][1]=='نماد': weights=[34,27,39]
    if n==3 and rows[0][0]=='واژه / شماره': weights=[28,28,44]
    if n==3 and rows[0][0]=='سؤال': weights=[11,27,62]
    widths=[total*v/sum(weights) for v in weights]
    for i,r in enumerate(rows):
        boxes=[]
        for j,c in enumerate(r):
            if j>=n: continue
            boxes.append(layout(c,widths[j]-12,size-0.65,bold=i==0,ltr=is_english(c)))
        rh=max(height(a) for a in boxes)+9
        rect(L,y,total,rh,PALE if i==0 else ('#f5f8f8' if i%2==0 else '#ffffff'))
        x=R
        for j,lay in enumerate(boxes):
            x-=widths[j]
            links=link_re.findall(r[j])
            attr=None
            if len(links)==1:
                t=links[0][1];attr=f"dest='{t[1:]}'" if t.startswith('#') else f"uri='{t}'"
            if attr:cr.tag_begin(cairo.TAG_LINK,attr)
            draw(lay,x+6,y+4,TEAL if i==0 else INK)
            if attr:cr.tag_end(cairo.TAG_LINK)
        line(L,y+rh,R,y+rh);y+=rh
    return y+8
def content(body,y,size):
    blocks=re.split(r'\n\s*\n',body.strip())
    for block in blocks:
        if not block.strip():continue
        if block.lstrip().startswith('|'): y=table(block,y,size)
        elif block.startswith('<div class="formula"'):
            val=re.sub(r'<[^>]+>','',block)
            lay=layout(val,R-L-24,size+1,ltr=True)
            h=height(lay)
            rect(L,y,R-L,h+8,'#eef5f4')
            # left alignment for unambiguous equation order
            draw(lay,L+12,y+4,TEAL);y+=h+13
        elif block.startswith('- '):
            for item in block.splitlines():
                y=paragraph('• '+item.removeprefix('- '),L+6,y,R-L-6,size,ltr=is_english(item),gap=4)
        else:
            y=paragraph(block.replace('\n',' '),L,y,R-L,size,ltr=is_english(block),gap=6)
    return y
# Establish destinations for links and use consistent, readable page styles.
for i,page in enumerate(pages,1):
    title,meta,*body=page.strip().splitlines()
    tag,notes=re.match(r'<!-- META (.*?) -->',meta).group(1).split('|',1)
    tag=tag.strip();notes=notes.strip();title=title[2:];body='\n'.join(body);body=re.sub(r'<a name="p\d+"></a>\s*','',body)
    cr.tag_begin(cairo.TAG_DEST,f"name='p{i}' x=0 y=0")
    cr.tag_end(cairo.TAG_DEST)
    if tag=='cover':
        rect(0,0,W,H,'#eaf2f0');rect(0,0,W,22,'#145c65')
        paragraph('کنکور آموزش پزشکی ۱۴۰۶',L,220,R-L,16,True,TEAL)
        rect(R-130,262,130,5,'#1c6b6d')
        y=paragraph(title,L,290,R-L,36,True,TEAL,gap=22)
        for b in re.split(r'\n\s*\n',body.strip()):
            y=paragraph(b,L,y,R-L,15,False,TEAL,gap=12)
        line(L,756,R,756)
        paragraph('Medical Education Exam · Study Guide',L,762,R-L,10,col=MUTED,ltr=True)
    else:
        rect(0,0,W,H,'#ffffff')
        paragraph('زبان عمومی انگلیسی · ۱۴۰۶',R-285,23,285,8.5,col=MUTED,gap=0)
        paragraph(labels[tag],L,23,200,8.5,col=MUTED,gap=0)
        line(L,44,R,44)
        title_layout=layout(title,R-L,19,True)
        draw(title_layout,L,54,TEAL)
        y=54+height(title_layout)+9
        start=y
        # Probe layout in a recording surface before writing to real PDF.
        real=cr
        probe_sizes=[13.0,12.7,12.4,12.1,11.8,11.5,11.2,10.8]
        for size in probe_sizes:
            rec=cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA,None)
            cr=cairo.Context(rec)
            end=content(body,start,size)
            cr=real
            if end<=786:break
        else: raise RuntimeError(f'Page {i} overflows: {end:.1f}')
        end=content(body,start,size)
        print(f'{i:02} {size:5.2f} {end:6.1f} {title}')
        line(L,801,R,801)
        paragraph(notes,R-295,805,295,8.8,col=MUTED,gap=0)
        paragraph(f'{fa(i)} / {fa(len(pages))}',L,805,110,8.8,col=MUTED,ltr=True,gap=0)
    cr.show_page()
surface.finish()

