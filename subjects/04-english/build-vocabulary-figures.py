#!/usr/bin/env python3
"""Original small semantic illustrations; no stock art, external assets, or external fonts required.
Run with /usr/bin/python3 build-vocabulary-figures.py (python3-cairo).
"""
import cairo, math
from pathlib import Path
W,H,S=120,72,2
INK='#24454e';T='#398489';L='#a9d4d1';BG='#eff6f5';R='#c17457';RL='#efd4ca';B='#58758b';Y='#dba963';WH='#ffffff';GY='#8c9ea0'
dst=Path(__file__).resolve().parent/'figures';dst.mkdir(exist_ok=True)
C=None
def col(c):
 C.set_source_rgb(*(int(c[k:k+2],16)/255 for k in (1,3,5)))
def line(x,y,a,b,c=INK,w=2):
 col(c);C.set_line_width(w);C.move_to(x,y);C.line_to(a,b);C.stroke()
def path(points,c=INK,w=2,fill=None,close=False):
 C.new_path();C.move_to(*points[0])
 for p in points[1:]:C.line_to(*p)
 if close:C.close_path()
 if fill:col(fill);C.fill_preserve()
 col(c);C.set_line_width(w);C.stroke()
def rect(x,y,w,h,fill=L,stroke=T,r=3):
 C.new_path()
 if r:
  C.arc(x+w-r,y+r,r,-math.pi/2,0);C.arc(x+w-r,y+h-r,r,0,math.pi/2);C.arc(x+r,y+h-r,r,math.pi/2,math.pi);C.arc(x+r,y+r,r,math.pi,math.pi*1.5);C.close_path()
 else:C.rectangle(x,y,w,h)
 col(fill);C.fill_preserve();col(stroke);C.set_line_width(1.6);C.stroke()
def circ(x,y,r,fill=L,c=T,w=1.6):
 C.new_path();C.arc(x,y,r,0,math.tau);col(fill);C.fill_preserve();col(c);C.set_line_width(w);C.stroke()
def ring(x,y,r,c=T,w=2):
 C.new_path();C.arc(x,y,r,0,math.tau);col(c);C.set_line_width(w);C.stroke()
def arrow(x,y,a,b,c=T,w=2.2,sz=6):
 line(x,y,a,b,c,w);ang=math.atan2(b-y,a-x);path([(a-sz*math.cos(ang-.55),b-sz*math.sin(ang-.55)),(a,b),(a-sz*math.cos(ang+.55),b-sz*math.sin(ang+.55))],c,w)
def arc(x,y,r,a,b,c=T,w=2,tip=True):
 C.new_path();C.arc(x,y,r,a,b);col(c);C.set_line_width(w);C.stroke()
 if tip:
  X=x+r*math.cos(b);Yy=y+r*math.sin(b);ang=b+math.pi/2;path([(X-6*math.cos(ang-.55),Yy-6*math.sin(ang-.55)),(X,Yy),(X-6*math.cos(ang+.55),Yy-6*math.sin(ang+.55))],c,w)
def txt(x,y,s,c=INK,size=10):
 C.select_font_face('Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);C.set_font_size(size);e=C.text_extents(s);col(c);C.move_to(x-e.x_bearing-e.width/2,y-e.y_bearing-e.height/2);C.show_text(s)
def check(x,y,c=T,s=1):path([(x-6*s,y),(x-1*s,y+5*s),(x+8*s,y-6*s)],c,2.8*s)
def cross(x,y,c=R,s=1):line(x-5*s,y-5*s,x+5*s,y+5*s,c,2.5*s);line(x+5*s,y-5*s,x-5*s,y+5*s,c,2.5*s)
def plus(x,y,c=T,s=1):line(x-5*s,y,x+5*s,y,c,2.5*s);line(x,y-5*s,x,y+5*s,c,2.5*s)
def person(x,y,s=1,c=T,fill=L):
 circ(x,y-12*s,5*s,fill,c);path([(x-9*s,y+11*s),(x-7*s,y-2*s),(x+7*s,y-2*s),(x+9*s,y+11*s)],c,1.7,fill,True)
def doc(x,y,w=25,h=36,c=T,fill=WH):
 rect(x,y,w,h,fill,c,2)
 for r in range(3):line(x+5,y+10+r*7,x+w-5,y+10+r*7,c,1.3)
def bars(vals,x=18,base=59,step=23,c=T,fill=L):
 for i,v in enumerate(vals):rect(x+i*step,base-v,13,v,fill,c,1)
 line(x-5,base,x+len(vals)*step-5,base,INK,1.4)
def shield(x,y,s=1,c=T):
 path([(x-11*s,y-12*s),(x+11*s,y-12*s),(x+11*s,y+2*s),(x,y+13*s),(x-11*s,y+2*s)],c,1.8,L,True);check(x,y-1*s,c,.7*s)
def star(x,y,r=9,c=Y):
 pts=[(x+(r if k%2==0 else r*.48)*math.sin(k*math.pi/5),y-(r if k%2==0 else r*.48)*math.cos(k*math.pi/5)) for k in range(10)];path(pts,c,1.5,c,True)
def wave(x,y,w,ampl,n=2,c=T,decay=0):
 pts=[(x+w*i/60,y+ampl*(1-decay*i/60)*math.sin(i/60*n*math.tau)) for i in range(61)];path(pts,c,2)
def bulb(x,y,fill=Y):
 circ(x,y-5,10,fill,INK);rect(x-5,y+5,10,8,GY,INK,1)
 for a in [-2.6,-1.6,-.5, .1, -3.1]:line(x+14*math.cos(a),y-5+14*math.sin(a),x+19*math.cos(a),y-5+19*math.sin(a),Y,1.8)
def drop(x,y,s=1,c=B):
 path([(x,y-10*s),(x-6*s,y),(x-7*s,y+4*s),(x,y+8*s),(x+7*s,y+4*s),(x+6*s,y)],c,1.4,L,True)
def virus(x,y,s=1,c=R):
 circ(x,y,7*s,RL,c)
 for k in range(8):
  a=k*math.tau/8;line(x+7*s*math.cos(a),y+7*s*math.sin(a),x+11*s*math.cos(a),y+11*s*math.sin(a),c,1.8);circ(x+11*s*math.cos(a),y+11*s*math.sin(a),1.5*s,RL,c,.7)
def magnify(x,y,r=13):
 ring(x,y,r,T,2.8);line(x+r*.7,y+r*.7,x+r*1.5,y+r*1.5,T,4)
def plant(x,y,s=1,lush=True):
 rect(x-10*s,y+13*s,20*s,9*s,Y,INK,1)
 line(x,y+12*s,x,y-16*s,T,2)
 for v,sign in [(-11,-1),(-4,1),(3,-1)]:
  if lush:path([(x,y+v*s),(x+sign*15*s,y+(v-9)*s),(x+sign*12*s,y+(v+1)*s)],T,1,L,True)
  else:path([(x,y+v*s),(x+sign*12*s,y+(v+6)*s),(x+sign*7*s,y+(v+10)*s)],R,1,RL,True)
def hand(x,y,c=T):
 # palm and four tips (simple silhouette)
 path([(x-9,y+13),(x-13,y),(x-9,y-4),(x-5,y+1),(x-5,y-15),(x,y-15),(x,y-5),(x+3,y-17),(x+7,y-16),(x+6,y-4),(x+10,y-12),(x+13,y-10),(x+10,y+7),(x+5,y+13)],c,1.6,L,True)
def target(x,y,r=16):
 for rad in [r,r*.67,r*.33]:ring(x,y,rad,T,1.6)
 circ(x,y,2,T,T)
def clock(x,y,r=16):
 circ(x,y,r,WH,T);line(x,y,x,y-r*.6,INK);line(x,y,x+r*.5,y+3,INK)
def bubble(x,y,w=22,h=18,c=T,fill=WH):
 rect(x,y,w,h,fill,c,4);path([(x+5,y+h),(x+5,y+h+6),(x+11,y+h)],c,1.4,fill,True)
def gate(x,y):line(x,y-23,x,y+23,R,4)
def triangle(x,y,c=R):
 path([(x,y-15),(x-16,y+13),(x+16,y+13)],c,2,RL,True);line(x,y-6,x,y+3,c,2.4);circ(x,y+8,1.6,c,c)
def vessel(x,y,width):
 path([(x-17,y-width),(x+17,y-width)],R,3)
 path([(x-17,y+width),(x+17,y+width)],R,3)
 for k in range(3):circ(x-9+k*9,y,2.5,RL,R,.7)
def bolt(x,y,c=Y):
 path([(x+2,y-17),(x-10,y+1),(x-1,y+1),(x-5,y+18),(x+12,y-4),(x+3,y-4)],INK,1.3,c,True)
def setup():
 global C
 sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*S,H*S);C=cairo.Context(sf);C.scale(S,S);C.set_line_cap(cairo.LINE_CAP_ROUND);C.set_line_join(cairo.LINE_JOIN_ROUND)
 col(WH);C.paint();rect(2,2,116,68,BG,'#dce9e8',5)
 return sf
def draw(w):
 # Each drawing is a meaning-specific mini-scene. Comparisons read left to right.
 if w=='diminish':bars([40,30,17,9]);arrow(18,10,101,35,R)
 elif w=='association':
  for a,b in [((22,45),(41,32)),((41,32),(57,40)),((57,40),(78,24)),((78,24),(98,15))]:line(*a,*b,T,1.6)
  for x,y in [(22,45),(41,32),(57,40),(78,24),(98,15)]:circ(x,y,4,WH,T)
 elif w=='conclusive':
  doc(36,12,31,47);circ(76,35,15,L,T);check(76,35,T,1.15)
 elif w=='minimize':
  for i in range(5):rect(13+i*18,44-i*0,11,13,RL,R,1)
  arrow(18,28,87,28);rect(98,46,8,9,L,T,1);arrow(103,17,103,41)
 elif w=='informed':
  doc(12,13,23,38);doc(40,19,21,30);arrow(65,32,76,32);person(91,51);bulb(93,25)
 elif w=='impair':
  bulb(25,36);arrow(47,35,70,35,R);bulb(91,36,GY);cross(101,16,R)
 elif w=='mitigate':
  bolt(21,34,R);arrow(36,35,47,35,R);shield(61,35,1.1);arrow(76,35,91,35,GY);circ(100,35,3,RL,R)
 elif w=='susceptible':
  shield(27,34);cross(44,17,R,.7);virus(62,24,.8);arrow(69,34,82,41,R,2.3);person(95,45,1,R,RL)
 elif w=='contribute-to':
  for y in [16,36,56]:circ(22,y,5,L,T);arrow(30,y,67,36)
  rect(73,24,28,24,L,T);plus(87,36)
 elif w=='preventive':
  virus(22,35,1);arrow(38,35,48,35,R);shield(65,35,1.4);person(98,42,.9)
 elif w=='dubious':
  doc(25,12,36,48);magnify(70,34,16);txt(70,34,'?',R,21)
 elif w=='allocate':
  for i in range(3):circ(17,19+i*17,5,Y,INK)
  for a,b in [(19,14),(36,37),(53,60)]:arrow(27,a,70,b if b<60 else 56)
  for y in [7,29,51]:rect(74,y,28,14,L,T);circ(88,y+7,3,Y,INK)
 elif w=='adverse':
  path([(15,18),(36,26),(54,23),(75,43),(101,53)],R,3);arrow(85,43,103,55,R);triangle(88,18)
 elif w=='alleviate':
  person(26,48,.9,R,RL);rect(14,11,24,15,RL,R);arrow(50,36,73,36);person(95,48);rect(88,19,14,7,L,T);check(94,13)
 elif w=='deleterious':
  plant(24,34,.8);arrow(42,34,74,34,R);plant(94,34,.8,False);cross(94,12,R)
 elif w=='overstate':
  bars([17,43],27,60,49,R,RL);txt(33,36,'10',INK,11);txt(82,9,'30',R,11);arrow(47,25,73,17,R)
 elif w=='recur':
  circ(60,36,11,RL,R);arc(60,36,26,-1.6,1.9,T);arc(60,36,26,1.9,4.7,T);triangle(60,36,R)
 elif w=='compensate-for':
  rect(10,35,19,21,L,T);rect(31,35,19,21,WH,GY);cross(40,46,R);arrow(56,39,76,39);rect(79,35,19,21,L,T);plus(88,23);check(106,45,T,.7)
 elif w=='recruit':
  person(15,40,.86);person(36,40,.86);arrow(47,34,64,34);rect(68,15,40,44,WH,T);person(88,42,.9);plus(102,19,T,.8)
 elif w=='trace':
  for x,y in [(16,53),(33,45),(49,31),(67,23)]:circ(x,y,3,GY,T)
  path([(16,53),(33,45),(49,31),(67,23),(89,17)],T,1.2);magnify(91,20,12);star(91,20,5)
 elif w=='relapse':
  path([(12,18),(33,43),(52,53),(71,45),(100,15)],T,2.5);circ(15,18,4,RL,R);circ(100,15,4,RL,R);arrow(77,38,102,13,R);check(52,54,T,.65)
 elif w=='aggressive':
  person(24,47,1,R,RL);bubble(34,11,35,26,R,RL);bolt(51,23,R);arrow(72,35,98,35,R,3);person(105,52,.6)
 elif w=='neutralize':
  circ(19,35,12,RL,R);txt(19,35,'+',R,17);circ(49,35,12,L,T);txt(49,35,'−',T,17);arrow(65,35,83,35);circ(99,35,12,WH,INK);txt(99,35,'0',INK,15)
 elif w=='discern':
  for x,y in [(19,27),(30,46),(40,18),(49,40),(61,23),(74,49),(88,25)]:circ(x,y,3,GY,GY)
  magnify(77,34,22);path([(60,40),(77,18),(94,40)],T,2.5)
 elif w=='promote':
  person(21,46);arrow(36,49,87,15,T,3);star(92,16,11);rect(52,51,48,9,L,T)
 elif w=='consensus':
  for x,y in [(21,28),(60,20),(99,28)]:person(x,y+15,.75)
  for x,y in [(28,46),(60,38),(90,46)]:arrow(x,y,60,56)
  circ(60,57,11,WH,T);check(60,57)
 elif w=='halt':
  arrow(13,35,61,35,T,3);gate(67,35);rect(81,19,25,31,RL,R);txt(93,35,'II',R,15)
 elif w=='enhance':
  bars([13,23,35,47]);arrow(22,53,101,8,T,2.5);star(96,14,7)
 elif w=='conceal':
  circ(30,35,13,Y,INK);arrow(46,35,67,35);rect(73,16,32,40,GY,INK);path([(76,19),(103,19),(103,53),(76,53)],INK,1,close=True);line(79,17,79,56,INK,2)
 elif w=='subtle':
  circ(36,35,19,'#b8d9d6',T);circ(83,35,19,'#a9d4d1',T);magnify(83,35,12)
 elif w=='account-for':
  for i in range(12):circ(13+(i%4)*15,17+(i//4)*17,5,L if i<6 else WH,T if i<6 else GY)
  txt(89,27,'6/12',INK,13);txt(89,45,'50%',T,14)
 elif w=='encompass':
  rect(11,10,98,52,WH,T,8);circ(29,32,10,L,T);rect(51,24,21,21,RL,R);path([(92,20),(80,43),(104,43)],INK,1.5,Y,True)
 elif w=='acknowledge':
  person(20,43);bubble(35,9,31,25);check(50,21,T);doc(81,18,25,39);line(86,35,101,35,R,2);check(94,51,T,.8)
 elif w=='realize':
  target(92,35,19);arrow(33,52,90,35,T,3);person(16,45,.85);star(91,35,4)
 elif w=='collide-with':
  rect(11,25,30,21,L,T);rect(80,25,29,21,RL,R);arrow(41,35,55,35);arrow(80,35,65,35,R);star(60,35,11,Y)
 elif w=='refrain-from':
  person(19,45);bubble(32,14,29,22);path([(41,26),(52,26)],T,3);circ(80,35,19,WH,R,3);line(67,22,93,48,R,3);bubble(73,25,14,14,T,WH)
 elif w=='predispose':
  for x,y in [(16,18),(16,35),(16,52)]:circ(x,y,6,RL,R);txt(x,y,'!',R,9)
  for y in [18,35,52]:arrow(35,y,67,35,R,1.8)
  person(82,46,1,R,RL);circ(103,18,7,RL,R);txt(103,18,'!',R,12)
 elif w=='subside':
  wave(9,35,102,22,3,R,.93);line(9,58,111,58,GY,1)
 elif w=='manipulate':
  rect(14,15,90,44,WH,T)
  for y,x in [(24,36),(36,75),(48,56)]:line(22,y,96,y,GY,1.8);circ(x,y,5,L,T)
  arrow(77,19,91,19,R);hand(77,51)
 elif w=='dislocated':
  rect(12,11,23,23,WH,T,8);rect(12,38,23,23,WH,T,8);circ(23,36,6,L,T)
  arrow(43,36,65,36,R);rect(75,10,23,24,WH,T,8);rect(92,39,23,22,RL,R,8);circ(87,35,5,RL,R)
 elif w=='inflamed':
  for r in [25,19,12]:circ(60,36,r,RL if r!=12 else R,R,.8)
  for a in range(0,360,60):a=math.radians(a);line(60+28*math.cos(a),36+28*math.sin(a),60+33*math.cos(a),36+33*math.sin(a),R,2)
 elif w=='acclaimed':
  person(60,45,1.3);star(60,12,10)
  for x in [18,101]:hand(x,38);line(x-6,13,x+1,9,Y,2);line(x+3,17,x+10,12,Y,2)
 elif w=='light-headed':
  person(61,49,1.5);arc(61,24,14,3.4,6.1,GY,2,False);star(39,16,5,Y);star(83,16,5,Y);path([(55,11),(62,8),(69,11)],T,1.3)
 elif w=='numb':
  hand(54,37,GY)
  for y in [24,36,48]:arrow(13,y,36,y,B,1.3);cross(42,y,R,.65)
  txt(94,36,'?',GY,18)
 elif w=='suppress':
  for i,h in enumerate([8,13,19,25]):rect(21+i*20,58-h,12,h,RL,R,1)
  rect(16,25,86,9,GY,INK);arrow(60,8,60,22,R,3);line(16,59,106,59,INK,1.4)
 elif w=='futile':
  target(96,35,18);gate(62,35)
  for y in [18,35,52]:arrow(13,y,55,y,R,1.8);cross(61,y,R,.6)
 elif w=='viable':
  path([(17,54),(43,54),(43,36),(69,36),(69,18),(95,18)],T,2.5);arrow(17,54,42,54,T)
  circ(99,18,12,L,T);check(99,18)
 elif w=='scant':
  rect(13,12,94,49,WH,T)
  for x,y in [(26,49),(42,49),(59,49)]:circ(x,y,5,Y,INK)
  txt(91,35,'3',R,19)
 elif w=='dwindle':
  for j,n in enumerate([5,3,1]):
   for k in range(n):circ(22+j*37,59-k*10,4,L,T)
  arrow(28,13,101,43,R,2.1)
 elif w=='humidify':
  rect(12,43,34,18,L,T);wave(17,35,28,3,1,B);drop(55,27,.65);drop(76,18,.8);drop(94,35,.9);drop(60,49,.75)
 elif w=='hazardous':
  triangle(60,34);bolt(60,35,R);line(14,56,106,56,INK,1.6)
 elif w=='exacerbate':
  wave(10,38,100,6,3,R,-2.5);line(10,38,110,38,GY,.8);arrow(15,19,105,8,R,1.6)
 elif w=='contaminate':
  rect(27,29,65,30,WH,T,6);path([(32,45),(87,45)],T,1.4)
  virus(54,44,.8);virus(84,15,.8);arrow(83,25,68,36,R)
 elif w=='tranquilize':
  # aroused alert animal becoming calm; no treatment instructions
  for x,c,fill in [(27,R,RL),(91,T,L)]:
   circ(x,37,15,fill,c);path([(x-15,26),(x-20,12),(x-7,22)],c,1,fill,True);path([(x+15,26),(x+20,12),(x+7,22)],c,1,fill,True)
   line(x-9,34,x-4,34,c,2);line(x+4,34,x+9,34,c,2)
  arrow(47,37,71,37,T);txt(94,13,'Z',T,12)
 elif w=='subsequent':
  for i in range(3):circ(22+i*38,36,12,L if i==2 else WH,T);txt(22+i*38,36,str(i+1),INK,12)
  arrow(35,36,46,36);arrow(73,36,84,36);check(98,56,T,.7)
 elif w=='moldy':
  rect(18,15,84,45,Y,INK,13)
  for x,y,r in [(34,29,8),(70,45,9),(89,28,6),(49,52,5)]:
   circ(x,y,r,T,INK,1);circ(x-2,y-2,r*.48,GY,T,.7)
 elif w=='clotting':
  vessel(60,36,18)
  for p in [(56,33),(61,38),(67,33),(55,41),(68,42),(63,29)]:circ(*p,5,RL,R,.8)
  for x in [20,31,88,100]:circ(x,36,3,RL,R)
  arrow(14,23,39,23,R,1.3);arrow(85,23,105,23,R,1.3)
 elif w=='thrive':
  plant(21,42,.65);arrow(38,34,64,34);plant(87,31,1.2);star(103,12,8)
 elif w=='continuum':
  for i in range(9):
   k=i/8;v=lambda a,b:round(a+(b-a)*k)
   c='#%02x%02x%02x'%(v(220,49),v(235,119),v(233,128));rect(11+i*11,24,12,23,c,c,0)
  arrow(12,57,109,57,T,1.8)
 elif w=='reject':
  doc(24,10,45,48);circ(87,35,17,RL,R);cross(87,35,R,1.5)
 elif w=='cease':
  wave(9,35,48,15,2,T);gate(62,35);line(67,35,107,35,GY,2.2)
 elif w=='dilatation':
  vessel(30,36,6);arrow(48,36,68,36);vessel(89,36,15);arrow(89,27,89,18,R,1.6);arrow(89,45,89,54,R,1.6)
 elif w=='sustain':
  line(11,48,110,48,INK,1.2);path([(14,24),(107,24)],T,3)
  for x in [16,45,75,105]:circ(x,24,4,L,T);line(x,24,x,48,GY,1)
  arrow(17,59,103,59,T)
 elif w=='reluctant':
  person(32,44,1.4);arrow(49,39,72,39,GY,1.8);rect(80,15,24,41,WH,T);line(57,17,64,23,R,1.8);txt(59,16,'?',R,12);path([(45,42),(53,47),(42,51)],R,2)
 elif w=='manifestation':
  circ(27,36,18,WH,GY);txt(27,36,'?',GY,18);arrow(48,36,73,36);circ(92,36,17,RL,R);star(92,36,9,R)
 elif w=='current':
  clock(22,32,12);clock(60,32,17);clock(99,32,12);circ(60,32,3,T,T);line(42,56,78,56,T,3);txt(60,62,'NOW',T,8)
 elif w=='perform':
  person(25,42);doc(59,11,34,49)
  for y in [23,38,48]:check(96,y,T,.8)
  arrow(39,36,54,36)
 elif w=='attenuate':
  wave(8,35,104,24,4,B,.93);line(8,35,112,35,GY,.8)
 elif w=='intervention':
  path([(12,14),(32,26),(54,42)],R,2.5);circ(57,42,7,Y,INK);arrow(57,12,57,32,T,3);path([(64,40),(86,30),(108,17)],T,2.5)
 elif w=='elucidate':
  rect(12,13,34,45,WH,GY);txt(29,35,'?',GY,24);arrow(48,36,70,36);bulb(91,35)
 elif w=='potent':
  bolt(60,34,Y)
  for a in [0,math.pi/2,math.pi,3*math.pi/2]:
   arrow(60+20*math.cos(a),34+20*math.sin(a),60+30*math.cos(a),34+28*math.sin(a),T)
 elif w=='disrupt':
  for x in [17,37,83,103]:circ(x,36,7,L,T)
  line(24,36,30,36,T);line(90,36,96,36,T);line(44,36,53,36,T);line(67,36,76,36,T);bolt(60,35,R)
 elif w=='infected-with':
  person(60,44,1.65,R,RL);virus(59,43,.7);virus(92,18,.8);arrow(91,29,75,39,R)
 elif w=='put-on':
  person(20,40,.85);person(91,40,1.12);arrow(36,36,72,36);txt(21,58,'60',INK,11);txt(91,58,'65',T,11)
 elif w=='accused-of':
  person(87,44,1.15,R,RL);bubble(11,13,35,27,R,RL);txt(28,27,'!',R,19);arrow(47,32,70,40,R,3)
 elif w=='transmissible':
  person(18,43,1,R,RL);person(99,43,1,R,RL);virus(59,22,.8);arrow(32,35,87,35,R,2.5)
 elif w=='assess':
  doc(17,12,34,45);magnify(73,35,17);check(73,35,T,.85)
 elif w=='evaluate':
  doc(18,12,31,47);bars([13,29,41],61,56,14);star(102,11,6)
 elif w=='infer':
  for x,y in [(16,18),(25,36),(14,52)]:circ(x,y,5,L,T);arrow(x+6,y,68,36)
  bulb(91,36)
 elif w=='rely':
  path([(12,29),(108,29)],T,4);rect(49,33,22,25,L,T);rect(44,58,32,4,GY,INK,1);circ(60,19,8,Y,INK);arrow(60,9,60,14)
 elif w=='validate':
  doc(14,13,33,46);doc(59,13,33,46)
  for y in [23,33,43]:line(47,y,59,y,T,1.2);check(102,y,T,.6)
 elif w=='vary':
  bars([11,41,20,34],19,60,25);path([(25,44),(50,12),(75,35),(100,20)],B,1.8)
 elif w=='interpret':
  wave(11,35,35,12,2,B);arrow(49,35,68,35);bubble(72,16,36,34);path([(79,37),(85,29),(92,35),(101,24)],T,2)
 else:raise KeyError(w)

if __name__=='__main__':
 import re
 md=(Path(__file__).resolve().parent/'study-guide-1406.md').read_text()
 words=sorted(set(re.findall(r'!\[[^\]]+\]\(figures/([^/)]+)\.png\)',md)))
 for w in words:
  sf=setup();draw(w);sf.write_to_png(str(dst/(w+'.png')))
 print(f'{len(words)} original vocabulary images generated.')
