import numpy as np, math,sys,subprocess,wave
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from math import sin,cos,pi
W,H=1280,720
gold='#ffce75';mint='#5be5cb';pink='#ff8d9a';white='#f5f4ec';navy='#101a2b'
names='C D♭ D E♭ E F F♯ G A♭ A B♭ B'.split()
Y,X=np.mgrid[:H,:W];g=np.exp(-((X-640)**2+(Y-350)**2)/180000)
base=Image.fromarray(np.uint8(np.stack([10+9*g,16+25*g,30+30*g],2)))
@lru_cache(None)
def font(n,b):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def frame(t):
 im=base.copy();d=ImageDraw.Draw(im)
 def txt(x,y,s,n,c=white,b=False,anchor='mm'):
  d.text((x,y),s,font=font(n,b),fill=c,anchor=anchor)
 def ease(start,length):
  k=max(0,min(1,(t-start)/length));return k*k*(3-2*k)
 scenes=[(0,'The Tonnetz','Start on C. Each direction gives you a different interval.'),
 (4,'A perfect fifth','Move right from C to G, up seven semitones.'),
 (8,'A major third','Move up and right from C to E, up four semitones.'),
 (12,'A minor third','Move down and right from C to E♭, up three semitones.'),
 (16,'One triangle, one chord','C, E and G form C major. Listen for the three notes together.'),
 (21,'Across a shared edge','Keep C and G. Lower E to E♭ and you have C minor.'),
 (26,'A repeating map','Back to C major. Straighten the grid to see where it repeats.'),
 (31,'Four minor thirds','C → E♭ → F♯ → A → C. After an octave, the note name repeats.'),
 (37,'Three major thirds','C → E → A♭ → C. This direction also spans an octave.'),
 (43,'Matching edges','The top and bottom rows contain the same notes in the same order.'),
 (47,'From sheet to cylinder','Join the two green edges. The major thirds now form a loop.'),
 (54,'Two open ends','The pink rings match too. Follow the note names around each end.'),
 (59,'From cylinder to torus','Bend the tube until the two pink rings meet.'),
 (67,'One surface, twelve notes','Each note now appears once. The gold triangle is still C major.'),
 (74,'Two dimensions in 3D','You can travel around the tube or around the hole. Both paths loop.'),
 (81,'The same musical map','The shapes have stretched, but C, E and G are still neighbours.')]
 idx=max(i for i,row in enumerate(scenes) if row[0]<=t)
 start,title,cap=scenes[idx]
 txt(56,40,'H A R M O N I C    G E O M E T R Y     /     T O N N E T Z',15,mint,True,'lm')
 txt(1220,40,f'{idx+1:02}   /   16',17,white,False,'rm')
 txt(640,91,title,39,white,True)
 txt(640,655,cap,26)
 d.line((55,697,1225,697),'#34445a',3);d.line((55,697,55+1170*t/87,697),mint,3)
 f=ease(26.5,3.5);roll=ease(47.4,5.6);bend=ease(59.4,7)
 tilt=.29*ease(47,4)+.36*bend+.09*sin((t-67)*.55)*bend
 rot=-.66*ease(63,4)+2*pi*ease(68,6)+2*pi*ease(74,6)
 def pos(x,y):
  v=y-.5+.27*bend
  if not roll:return (640+(1-f)*92*(x+y-.67)+f*182*x,371+(1-f)*159*(x-y)-f*136*v,0)
  a=2*pi*roll*v/3;rad=(65+15*roll)/roll
  h=rad*sin(a);z=rad*(cos(a)-1)+80*roll
  if bend:
   u=pi*.5*x*bend+rot;R=(116+101*bend)/bend
   xx=(R+z)*sin(u);zz=(R+z)*cos(u)-R*(1-bend)
  else:xx=182*x;zz=z
  yaw=.36*sin(pi*roll)+.29*sin(pi*bend)
  xx,zz=xx*cos(yaw)+zz*sin(yaw),zz*cos(yaw)-xx*sin(yaw)
  return 640+xx,371-h*cos(tilt)+zz*sin(tilt),zz*cos(tilt)+h*sin(tilt)
 def line(p,q,col,width=4,amt=1):
  d.line([pos(*(a+(b-a)*i*amt/32 for a,b in zip(p,q)))[:2] for i in range(33)],col,width,joint='curve')
 def node(x,y,active=False):
  a,b,z=pos(x,y)
  if not 30<a<1250 or not 154<b<594:return
  n=names[(3*x+4*y)%12];r=24 if not roll else 18
  color=gold if active else '#aac7d7'
  d.ellipse((a-r,b-r,a+r,b+r),gold if active else navy,color,2)
  txt(a,b,n,21 if not roll else 16,navy if active else white,True)
 major=[(0,0),(0,1),(1,1)];minor=[(0,0),(1,0),(1,1)]
 tri=minor if 21.6<t<26 else major
 if not roll:
  pts=[(x,y) for x in range(-6,7) for y in range(-6,7) if (f<.01 or (-2<=x<=2 and -1<=y<=2))]
  for x,y in pts:
   for p in [(x+1,y),(x,y+1),(x+1,y+1)]:
    if p in pts:d.line([pos(x,y)[:2],pos(*p)[:2]],'#446279',3)
  hot=[(0,0)]
  if 4<=t<16:
   p=[(1,1),(0,1),(1,0)][idx-1];k=ease(start+.35,1)
   line((0,0),p,gold,7,k)
   if k>.9:hot.append(p)
  if 16<=t<31 or t>=43:
   hot=tri
   d.polygon([pos(*p)[:2] for p in tri],'#83603a',gold,5)
  if 31<=t<43:
   path=[(0,0),(1,0),(2,0),(-2,0),(-1,0),(0,0)] if t<37 else [(0,0),(0,1),(0,2),(0,-1),(0,0)]
   hot=[path[0]];j=0
   for p,q in zip(path,path[1:]):
    if abs(p[0]-q[0])+abs(p[1]-q[1])>1:
     if t-start>=j+.2:hot.append(q)
     continue
    k=ease(start+.35+j,.85);j+=1
    line(p,q,gold,7,k)
    if k>.95:hot.append(q)
  if 43<=t:
   for y in [-1,2]:line((-2,y),(2,y),mint,8,ease(43,1.2))
  for p in pts:node(*p,p in hot)
 else:
  items=[];N=12
  for i in range(-2*N,2*N):
   for j in range(-N,2*N):
    x=i/N;y=j/N
    P=[pos(a/N,b/N) for a,b in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
    z=sum(p[2] for p in P)/4
    v=(y+.5/N-.5+.27*bend)*2*pi*roll/3;u=(x+.5/N)*pi*.5*bend+rot
    l=.5+.45*(cos(v)*cos(u+.6)*.7+sin(v)*.7)
    col=(int(24+38*l),int(47+73*l),int(71+83*l))
    items.append((z,0,[p[:2] for p in P],col))
    if 0<=i<N and i<=j<N:items.append((z+.1,0,[P[k][:2] for k in ([0,2,3] if i==j else [0,1,2,3])],'#aa7534'))
    for k,ok in [(1,j%N==0),(3,i%N==0),(2,(i-j)%N==0),(4,j==2*N-1),(5,i==2*N-1)]:
     if not ok:continue
     A,B=(P[3],P[2]) if k==4 else (P[1],P[2]) if k==5 else (P[0],P[k])
     c='#9bb9cc';width=2
     if (k==1 and j==-N) or k==4:
      if t<54 or 77<t<81:c=mint;width=6
     if (k==3 and i==-2*N) or k==5:
      if 54<=t<68 or 74<=t<=77:c=pink;width=6
     if (k==1 and j==N and 0<=i<N) or (k==3 and i==0 and 0<=j<N) or (k==2 and i==j and 0<=i<N):c=gold;width=5
     items.append(((A[2]+B[2])/2+5,width,[A[:2],B[:2]],c))
  for z,width,P,col in sorted(items,key=lambda a:a[0]):
   if width:d.line(P,col,width)
   else:d.polygon(P,col)
  nodes=[]
  for x in range(-2,3-int(bend==1)):
   for y in range(-1,3-int(roll==1)):
    a,b,z=pos(x,y);v=(y-.5+.27*bend)*2*pi*roll/3;u=x*pi*.5*bend+rot
    if cos(v)*cos(u)*cos(tilt)+sin(v)*sin(tilt)>.02 or (54<=t<59 and abs(x)==2):
     nodes.append((z,x,y))
  for z,x,y in sorted(nodes):node(x,y,(x,y) in major)
 if t<30:
  im.paste(base.crop((0,0,W,129)),(0,0));im.paste(base.crop((0,611,W,H)),(0,611))
  txt(56,40,"H A R M O N I C    G E O M E T R Y     /     T O N N E T Z",15,mint,True,"lm");txt(1220,40,f"{idx+1:02}   /   16",17,white,False,"rm");txt(640,91,title,39,white,True);txt(640,655,cap,26);d.line((55,697,1225,697),"#34445a",3);d.line((55,697,55+1170*t/87,697),mint,3)
 return im
if 'test' in sys.argv:
 out=Image.new('RGB',(1440,1200))
 for i,t in enumerate([2,13,18,28,35,45,50,56,62,65,68,72,75,79,84]):
  out.paste(frame(t).resize((480,240)),(i%3*480,i//3*240))
 out.save('preview.jpg',quality=93);quit()
sr=44100
audio=np.zeros(sr*87)
def play(start,notes,dur=2.7):
 a=np.arange(int(sr*dur))/sr
 for n in notes:
  phase=2*np.pi*261.625565*2**(n/12)*a
  v=sum(vol*np.sin(k*phase)*np.exp(-a*k*.95) for k,vol in enumerate([0,1,.29,.13,.07,.04]))
  i=int(start*sr);audio[i:i+len(a)]+=.18*v*(1-np.exp(-a*100))*np.minimum(1,(dur-a)*6)/len(notes)**.5
play(.7,[0])
for t,n in [(4,7),(8,4),(12,3)]:
 play(t+.25,[0]);play(t+1.32,[n]);play(t+2.5,[0,n],1.5)
for t,n in [(16.4,4),(21.6,3),(26,4),(48,4),(55,4),(61,4),(67,4),(82,4)]:
 play(t,[0,n,7],4.4)
for t,step in [(31,3),(37,4)]:
 for i in range(12//step+1):play(t+.24+i,[step*i],1.7)
with wave.open('notes.wav','wb') as out:
 out.setparams((1,2,sr,0,'NONE',''));out.writeframes(np.int16(audio*32767).tobytes())
p=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size 1280x720 -framerate 24 -i - -i notes.wav -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart The-Tonnetz.mp4'.split(),stdin=subprocess.PIPE)
for i in range(87*24):
 t=i/24
 if t<47 or 53.1<t<59.4:
  if i%2==0 or i==0:buf=frame(t).tobytes()
 else:buf=frame(t).tobytes()
 p.stdin.write(buf)
p.stdin.close();sys.exit(p.wait())
