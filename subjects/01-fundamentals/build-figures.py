#!/usr/bin/env python3
"""Original educational diagrams for Fundamentals v2.0. Run /usr/bin/python3 build-figures.py."""
from pathlib import Path
import cairo, gi, ctypes, math
from ctypes.util import find_library
gi.require_version('Pango','1.0');gi.require_version('PangoCairo','1.0')
from gi.repository import Pango,PangoCairo
lib=ctypes.CDLL(find_library('pangocairo-1.0'));lib.pango_cairo_show_layout.argtypes=[ctypes.c_void_p,ctypes.c_void_p];lib.pango_cairo_show_layout.restype=None
cap=ctypes.pythonapi.PyCapsule_GetPointer;cap.argtypes=[ctypes.py_object,ctypes.c_char_p];cap.restype=ctypes.c_void_p
class Ptr(ctypes.Structure): _fields_=[('refcnt',ctypes.c_ssize_t),('type',ctypes.c_void_p),('ctx',ctypes.c_void_p)]
root=Path(__file__).resolve().parent/'figures';root.mkdir(exist_ok=True)
INK='#153340';TEAL='#17646b';LIGHT='#e7f2f1';PALE='#f0f4f7';GRAY='#597277';RULE='#a0b7bb';GOLD='#a75c33';GOLDLIGHT='#fff1df'
W=500
def color(v): cr.set_source_rgb(*[int(v[i:i+2],16)/255 for i in (1,3,5)])
def new(name,h):
    global cr,surf,H,filename
    H=h;filename=root/(name+'.png');surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*3,h*3);cr=cairo.Context(surf);cr.scale(3,3);color('#ffffff');cr.paint()
def finish(): surf.write_to_png(str(filename))
def box(x,y,w,h,fill=LIGHT,stroke=RULE,r=5):
    cr.new_path();cr.arc(x+w-r,y+r,r,-math.pi/2,0);cr.arc(x+w-r,y+h-r,r,0,math.pi/2);cr.arc(x+r,y+h-r,r,math.pi/2,math.pi);cr.arc(x+r,y+r,r,math.pi,3*math.pi/2);cr.close_path();color(fill);cr.fill_preserve();color(stroke);cr.set_line_width(.65);cr.stroke()
def line(x1,y1,x2,y2,c=RULE,w=1.2):
    color(c);cr.set_line_width(w);cr.move_to(x1,y1);cr.line_to(x2,y2);cr.stroke()
def arrow(x1,y1,x2,y2,c=TEAL,w=1.6,double=False):
    line(x1,y1,x2,y2,c,w)
    a=math.atan2(y2-y1,x2-x1)
    def head(x,y,t):
        color(c);cr.move_to(x,y);cr.line_to(x-6*math.cos(t-.48),y-6*math.sin(t-.48));cr.line_to(x-6*math.cos(t+.48),y-6*math.sin(t+.48));cr.close_path();cr.fill()
    head(x2,y2,a)
    if double:head(x1,y1,a+math.pi)
def label(x,y,w,h,s,size=11,bold=False,c=INK,ltr=False,align='center'):
    context=PangoCairo.FontMap.get_default().create_context();PangoCairo.context_set_resolution(context,72);context.set_base_dir(Pango.Direction.LTR if ltr else Pango.Direction.RTL)
    lay=Pango.Layout.new(context);lay.set_auto_dir(False);lay.set_width(int(w*Pango.SCALE));lay.set_alignment({'center':Pango.Alignment.CENTER,'right':Pango.Alignment.RIGHT,'left':Pango.Alignment.LEFT}[align]);lay.set_wrap(Pango.WrapMode.WORD_CHAR)
    font=Pango.FontDescription('Noto Sans' if ltr else 'Noto Sans Arabic');font.set_absolute_size(size*Pango.SCALE)
    if bold:font.set_weight(Pango.Weight.BOLD)
    lay.set_font_description(font);lay.set_text(s,-1)
    ink=lay.get_extents()[0];height=ink.height/Pango.SCALE
    while height>h+.1 and size>8.3:
        size-=.25;font.set_absolute_size(size*Pango.SCALE);lay.set_font_description(font);ink=lay.get_extents()[0];height=ink.height/Pango.SCALE
    if height>h+.1:raise ValueError(f'Overflow {filename.name}: {s} {height} > {h}')
    cr.move_to(x,y+(h-height)/2-ink.y/Pango.SCALE);color(c);lib.pango_cairo_show_layout(Ptr.from_address(id(cr)).ctx,cap(lay.__gpointer__,None))
def node(x,y,w,h,s,fill=LIGHT,sz=11,bold=False,c=INK,ltr=False):
    box(x,y,w,h,fill);label(x+3,y+1,w-6,h-2,s,sz,bold,c,ltr)

# 2 × 2 decision structure: independent axes.
new('reinforcement',137)
label(9,3,179,25,'اثر بر رفتار هدف',12,True,TEAL)
label(198,3,140,25,'افزودن محرک (+)',11,True,INK)
label(349,3,142,25,'حذف محرک (−)',11,True,INK)
node(9,33,179,40,'رفتار بیشتر ↑',PALE,12,True);node(198,33,140,40,'تقویت مثبت',LIGHT,12,True,TEAL);node(349,33,142,40,'تقویت منفی',LIGHT,12,True,TEAL)
node(9,79,179,40,'رفتار کمتر ↓',PALE,12,True);node(198,79,140,40,'تنبیه مثبت',GOLDLIGHT,12,True,GOLD);node(349,79,142,40,'تنبیه منفی',GOLDLIGHT,12,True,GOLD)
label(9,121,482,15,'ابتدا جهت تغییر رفتار، سپس اضافه یا حذف محرک',9.8,False,GRAY)
finish()

# memory pathway plus explicit return.
new('memory',136)
node(347,32,143,51,'ثبت حسی\nمحرک‌های گذرا',PALE,12,True)
node(176,32,143,51,'حافظه کاری\nپردازش فعال',LIGHT,12,True)
node(5,32,143,51,'حافظه بلندمدت\nدانش ذخیره‌شده',LIGHT,12,True)
arrow(347,57,319,57);arrow(176,57,148,57)
label(299,1,70,26,'توجه',10,True,TEAL);label(130,1,68,26,'رمزگذاری',10,True,TEAL)
line(76,83,76,111,TEAL);line(76,111,246,111,TEAL);arrow(246,111,246,83)
label(106,111,115,23,'بازیابی دانش پیشین',10,True,TEAL)
label(347,89,143,36,'بدون توجه: اغلب محو می‌شود',10.3,False,GRAY)
finish()

# triadic model, paired with steps.
new('bandura',173)
node(181,2,138,47,'عامل شخصی\nباور و انتظار',LIGHT,11.5,True)
node(26,91,151,48,'محیط\nفرهنگ و بازخورد',PALE,11.5,True)
node(323,91,151,48,'رفتار\nتمرین و انتخاب',PALE,11.5,True)
arrow(191,49,140,90,double=True);arrow(309,49,360,90,double=True);arrow(178,115,322,115,double=True)
label(180,72,140,32,'تأثیرِ متقابل',11,True,TEAL)
label(5,145,490,25,'مشاهده می‌تواند یادگیری ایجاد کند؛ اجرای رفتار به شرایط و انگیزش هم وابسته است.',10,False,GRAY)
finish()

# stages comparison, right-to-left arrows
new('curriculum',150)
label(378,0,115,28,'تایلر',13,True,TEAL);label(378,76,115,28,'تابا',13,True,TEAL)
cols=[375,252,129,6];w=113
for y,items in [(30,['۳ منبع هدف','۲ صافی هدف','هدف و تجربه','سازمان و ارزیابی']),(106,['تشخیص نیاز','هدف‌گذاری','محتوا و تجربه','سازمان و ارزیابی'])]:
    for x,s in zip(cols,items):node(x,y,w,38,s,LIGHT if y==30 else PALE,10.6,True)
    for a,b in zip(cols,cols[1:]):arrow(a,y+19,b+w,y+19)
label(6,70,365,32,'توجه تایلر به منابع و صافی؛ تأکید تابا بر شروع از نیاز و مشارکت معلم',10.1,False,GRAY)
finish()

# ladder sequence: 11 steps in organized columns (grouping for display only).
new('integration',164)
groups=[[(1,'جدایی (Isolation)'),(2,'آگاهی'),(3,'هماهنگ‌سازی'),(4,'تودرتویی (Nesting)')],[(5,'هماهنگی زمانی'),(6,'اشتراک'),(7,'همبستگی'),(8,'مکمل')],[(9,'چندرشته‌ای'),(10,'بین‌رشته‌ای'),(11,'فرارشته‌ای')]]
for j,g in enumerate(groups):
    x=337-j*165
    for k,(i,s) in enumerate(g):
        y=4+k*32;node(x,y,157,29,f'{str(i).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))}. {s}',LIGHT if j==2 else PALE,10.6,True)
label(5,134,490,26,'ترتیب ۱ تا ۱۱ از راست به چپ؛ میزان ادغام، نه نمره کیفیت',10.6,True,TEAL)
finish()

# 2x2 Merrill primary forms.
new('merrill',119)
label(194,0,145,23,'توضیحی (ارائه)',11.4,True,TEAL);label(350,0,143,23,'پرسشی (فراخوان)',11.4,True,TEAL)
node(7,26,171,39,'تعمیم / قاعده',PALE,11.5,True);node(194,26,145,39,'بیان قاعده',LIGHT,11.5,True);node(350,26,143,39,'بازگویی قاعده',LIGHT,11.5,True)
node(7,71,171,39,'نمونه / مصداق',PALE,11.5,True);node(194,71,145,39,'نمایش مثال',LIGHT,11.5,True);node(350,71,143,39,'تمرین روی مثال',LIGHT,11.5,True)
finish()

new('methods',159)
for row,(name,items) in enumerate([('PBL',['مسئله آغازین','نیاز یادگیری','مطالعه و بازگشت']),('TBL',['پیش‌مطالعه','آزمون فردی / تیمی','کاربرد گروهی']),('CBL',['مورد ساختاریافته','تحلیل هدایت‌شده','جمع‌بندی استدلال'])]):
    y=6+row*50;node(425,y,67,39,name,PALE,12,True,ltr=True)
    for x,s in zip([285,145,5],items):node(x,y,133,39,s,LIGHT,10.8,True)
    for x1,x2 in [(285,278),(145,138)]:arrow(x1,y+19,x2,y+19)
finish()

# exact illustrative paired scores. Same Pearson correlation 1, different absolute agreement.
new('agreement',170)
for x,title,offset in [(9,'رتبه و نمره برابر',0),(256,'رتبه برابر؛ ۱۰ نمره اختلاف',10)]:
    label(x,0,235,25,title,11,True,TEAL)
    px=x+34;py=129;pw=184;ph=92
    # x/y limits 0-100 (show 20–100 area; exact points labelled)
    def xy(a,b):return px+(a-20)/80*pw,py-(b-20)/80*ph
    line(px,py,px+pw,py,GRAY);line(px,py,px,py-ph,GRAY)
    for t in [20,60,100]:
        xx,yy=xy(t,20);line(xx,py,xx,py+3,GRAY)
        label(xx-13,py+3,26,15,str(t),8.5,False,GRAY,True)
        xx,yy=xy(20,t);line(px-3,yy,px,yy,GRAY);label(px-31,yy-8,25,16,str(t),8.5,False,GRAY,True)
    a,b=xy(20,20);c,d=xy(100,100);line(a,b,c,d,RULE,1)
    for n in [30,45,60,75,90]:
        xx,yy=xy(n,n+offset);color(TEAL if not offset else GOLD);cr.arc(xx,yy,3.8,0,math.tau);cr.fill()
    label(x,146,235,22,'ارزیاب اول (محور افقی) · ارزیاب دوم (عمودی)',9.4,False,GRAY)
finish()

# evidence pyramid: original, four trapezoids, labels outside/within left area.
new('miller',176)
levels=[('Does','کار واقعی؛ مشاهده طولی'),('Shows how','اجرای استاندارد؛ OSCE'),('Knows how','استدلال کاربردی؛ سؤال موردی'),('Knows','دانش پایه؛ سؤال مفهومی')]
for j,(en,fa) in enumerate(levels):
    y=6+j*40;center=109;top=12+j*48;bottom=top+46
    cr.move_to(center-top/2,y);cr.line_to(center+top/2,y);cr.line_to(center+bottom/2,y+35);cr.line_to(center-bottom/2,y+35);cr.close_path();color([TEAL,'#33858b','#78aeaf','#c8e1df'][j]);cr.fill()
    label(220,y,93,35,en,10,True,TEAL,True,'left')
    label(317,y,177,35,fa,10.5,True,INK,False,'right')
label(5,161,490,15,'سطح بالاتر نیازمند شاهد متناسب با عملکرد و زمینه است.',10,False,GRAY)
finish()
