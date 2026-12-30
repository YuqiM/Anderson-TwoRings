"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
two 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==16
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
title="Two rings, one spectrum"
code="JSP-001035"
credits="Clean ring illustration  •  Anderson preprint by OpenAI (2026)"
screen=[["Two rings, one spectrum","A clean cycle","12 or 14 sites","Only the size changes"],["At a single site","Probe energy zero","Width η > 0","Each frequency has weight 1/N"],["One peaks, one fades","Shrink the width","12 hits zero","14 has a gap around zero"],["The clean model","No random potential","H u = left + right","Periodic boundaries"],["Read the horizontal axis","θ = 2πj / N","E = 2 cos θ","The vertical axis means E = 0"],["Two extra sites","N switches halfway","12 → 14","Watch the vertical axis"],["Exactly on resonance","Two hits","2 / (N η)","Their combined contribution"],["Between resonances","No hits","η / (E² + η²)","For fixed E ≠ 0 this tends to zero"],["Reverse the order","Keep η = 0.2","Increase N","The ticks get closer"],["A circle average","At fixed positive width the sum is a Riemann sum","1 / √(4 + η²)","The same answer for either sequence of rings"],["Now sharpen the detector","Infinite size first, then η tends to zero","1 / √4  =  1/2","The density has an additional factor 1/π"],["Track the spacing","Let N grow through even values","η = 4 / N","The spacing and width shrink together"],["A split survives","Two limits for the same measurement protocol","0.6565    vs    0.3808","Multiples of four    •    even sizes in between"],["The Anderson problem","Independent weak uniform disorder on a lattice","H = adjacency + potential","Dimension at least three"],["What the question requires","Nonzero spectral weight on an open interval","μᵥ restricted to I  ≪  dE","All vectors on a common event of probability one"],["Try the two limit orders","Sweep the detector width in the lab","Fixed size or fixed width first?","The essay connects this distinction to the proposed proof"]]
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/6)
    if i>=16:
        txt(640,185,title,50,ice,'t')
        txt(640,286,'Yuqi Meng    /    '+code+'    /    Exposition v1.0.0',30,mint,'b')
        txt(640,389,credits,25)
        txt(640,440,'ChatGPT generated the lesson and code. Synthetic narration.',26,mist)
        txt(640,527,'Essay.pdf     •     Lab.html     •     Lesson.lean',28,gold)
        return im
    txt(63,46,code+'    /    '+title.upper(),20,mint,'b','lm')
    txt(1215,46,f'{i+1:02}  /  16',20,mist,'b','rm')
    txt(63,109,screen[i][0],47,ice,'t','lm')
    line(63,156,1217,156)
    def dot(x,y,c,r=7):D.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def card():
        a,b,c=screen[i][1:]
        txt(640,238,a,32,mist);txt(640,353,b,43,gold);txt(640,475,c,28,mint,'b')
    def side():
        a,b,c=screen[i][1:]
        txt(910,254,a,29,mist);txt(910,358,b,35,gold);txt(910,467,c,25,mint,'b')
    if i<9:
        n=14 if i in (3,7) or i in (0,2,5) and s>=3.5 else 12
        if i==8:n=12+4*int(v*15)
        cx=339;cy=355;r=155
        D.ellipse((cx-r,cy-r,cx+r,cy+r),outline=rail,width=4)
        line(cx-r-45,cy,cx+r+45,cy);line(cx,172,cx,533,gold,2)
        for j in range(n):
            a=2*math.pi*j/n
            x=cx+r*math.cos(a);y=cy-r*math.sin(a)
            if i==4:line(x,y,x,cy,rail)
            dot(x,y,gold if abs(math.cos(a))<1e-6 else mint,8 if n<20 else 5)
        txt(cx,553,'N = '+str(n),25);side()
    else:card()
    line(63,595,1217,595);line(63,595,63+1154*t/112,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(17):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1,apad=whole_dur=119[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','119','Film.mp4'],stdin=sp.PIPE)
for i in range(119*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
