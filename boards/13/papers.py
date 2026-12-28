"""Render the bilingual manuscripts from plain text. Python, ReportLab, Windows fonts."""
from pathlib import Path
import re,sys,hashlib,json,math
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from hand import S,T,direction,slope,witnesses,verify
from check import require
draft='--draft' in sys.argv
if not draft:
    from audit import verify as audit
    audit()
verify()
for f,file in [('R','georgia.ttf'),('B','georgiab.ttf'),('A','arial.ttf'),('AB','arialbd.ttf'),('M','consola.ttf'),('C','Deng.ttf'),('CB','Dengb.ttf'),('X','seguisym.ttf')]:
    fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+file))
W,H=A4
L=51; R=W-L; D=R-L
ink='#122F47'; fg='#1F3746'; accent='#006D67'; muted='#486371'; rust='#A2401D'; bg='#EBF5F2'; rule='#BCD6D3'
out=Path('tmp/pdfs' if draft else 'output/pdf')
out.mkdir(parents=True,exist_ok=True)
refs=[
('[1]  OEIS Foundation Inc. A277433. Martin Gardner’s minimal no-3-in-a-line problem, all slopes version.','https://oeis.org/A277433'),
('[2]  O. Aichholzer, D. Eppstein and E.-M. Hainzl. Geometric Dominating Sets. arXiv:2203.13170 (2022), p. 8, Tables 1 and 2. Journal version in Computational Geometry 108 (2023), 101913.', 'https://arxiv.org/pdf/2203.13170#page=8')]
def rect(x,y,w,h,color):
    if draw:
        pdf.setFillColor(HexColor(color));pdf.rect(x,H-y-h,w,h,stroke=0,fill=1)
def ln(x,y,u,v,color=rule,t=0.6):
    if draw:
        pdf.setLineWidth(t);pdf.setStrokeColor(HexColor(color));pdf.line(x,H-y,u,H-v)
def dot(x,y,r,col):
    if draw:
        pdf.setFillColor(HexColor(col));pdf.circle(x,H-y,r,fill=1,stroke=0)
def width(t,f,z):return fm.stringWidth(t,f,z)
def tx(x,y,t,f='R',z=10,col=fg,align='l'):
    if not draw:return
    t=str(t)
    w=width(t,f,z)
    x-=w*{'l':0,'c':.5,'r':1}[align]
    assert x>18 and x+w<W-18,(x,w,t)
    if any(ord(ch) not in fm.getFont(f).face.charWidths for ch in t):
        for ch in t:
            ff=f if ord(ch) in fm.getFont(f).face.charWidths else 'X'
            if ord(ch) not in fm.getFont(ff).face.charWidths:raise ValueError([f,t,ch])
            tx(x,y,ch,ff,z,col);x+=width(ch,ff,z)
        return
    pdf.setFillColor(HexColor(col));pdf.setFont(f,z);pdf.drawString(x,H-y,t)
def lines(t,f,z,w):
    # Keep English words whole. Attach punctuation to its preceding word in Chinese.
    tokens=re.findall(r'\(\d+, \d+\)|\d{1,3},\d{3}|[a-zA-Z0-9.()/_=+-]+|.',t) if f in ('C','CB') else t.split(' ')
    sep='' if f in ('C','CB') else ' '
    row=''
    for token in tokens:
        trial=(row+sep+token).strip() if sep else (row+token).lstrip()
        if width(trial,f,z)>w-4 and token not in '，。、“”）！：？、':
            yield row.rstrip();row=token.lstrip()
        else: row=trial
    if row:yield row.strip()
def para(t,offset=0,f=None,z=None,lead=None,col=fg,w=None):
    global y
    z=z or size; f=f or body
    for row in lines(t,f,z,w or D-2*offset):
        tx(L+offset,y+z,row,f,z,col)
        y+=lead or z*(1.55 if zh else 1.42)
def table(tab,widths,rh,z,mono=False):
    global y
    for i,row in enumerate(tab):
        rect(L,y,D,rh,ink if i==0 else '#F0F6F6' if i%2 else '#FAFCFB')
        x=L
        for j,(cell,frac) in enumerate(zip(row,widths,strict=True)):
            f=bold if i==0 else smallB if j==0 else 'M' if mono else body
            if i==0 and not zh:f='AB'
            assert width(str(cell),f,z)<frac*D-2,(cell,z)
            tx(x+frac*D/2,y+rh*.5+z*.34,cell,f,z,'#FFFFFF' if i==0 else accent if j==0 else fg,'c')
            x+=D*frac
        y+=rh
    ln(L,y,R,y)
    if draw:
        for i,row in enumerate(tab):
            md.append('| '+' | '.join(map(str,row))+' |')
            if not i:md.append('|'+'---|'*len(row))
        md.append('')
def cap(t):
    global y
    y+=5;para(t,f=small,z=9.35,lead=12.6,col=muted)
    if draw:md.extend(['*'+t+'*',''])
def diagram(caption):
    global y
    h=242
    ax=L+26;ay=y+216;s=16.8
    for a in (0,2,5,8,11):
        rect(ax+s*a-6,ay-12*s-6,12,12*s+12,bg)
        rect(ax-6,ay-s*a-6,12*s+12,12,bg)
    for a in range(13):
        ln(ax,ay-a*s,ax+s*12,ay-a*s,rule,.48)
        ln(ax+a*s,ay,ax+a*s,ay-s*12,rule,.48)
        tx(ax+a*s,ay+17,a,'A',8,muted,'c')
        tx(ax-15,ay-a*s+2.7,a,'A',8,muted,'r')
    ln(ax,ay,ax+12*s,ay-12*s,'#DB936F',1.15)
    for a,(i,j) in S.items():
        dot(ax+i*s,ay-j*s,6.7,rust if a in 'AC' else accent)
        tx(ax+i*s,ay-j*s+2.8,a,'AB',8,'#FFFFFF','c')
    bx=274+L
    tx(bx,y+24,'选点坐标' if zh else 'Selected points',bold,13,ink)
    tx(R-4,y+24,'(x, y)','M',11,muted,'r')
    for i,(a,(u,v)) in enumerate(S.items()):
        col=i//6;row=i%6
        x=bx+col*108;yy=y+58+30*row
        if not col:ln(bx,yy-19,R,yy-19)
        tx(x,yy,a,'AB',11,accent)
        tx(x+23,yy,f'({u}, {v})','M',11.8,fg)
    ln(bx,y+220,R,y+220)
    y+=h
    if draw:md.extend(['    '+'    '.join(a+str(S[a]) for a in names) for names in ('ABCD','EFGH','IJKL')]+[''])
    cap(caption)
def block(t):
    global y,eq
    key,_,v=t.partition(' ')
    if key=='#':
        para(v,f=bold,z=22 if zh else 23,lead=29,col=ink)
    elif key=='@subtitle':
        para(v,f=small,z=12.3,col=accent);y+=9
        tx(L,y+10,'Lin Chen','AB',11,ink)
        tx(R,y+10,'离散几何   /   计算研究稿' if zh else 'Discrete geometry   /   Research manuscript',small,10,muted,'r')
        y+=16
    elif key=='@new':
        para(v,f=bold,z=20.5,lead=27,col=ink)
    elif key=='##':
        para(v,f=bold,z=13.3,lead=18,col=accent)
    elif key=='@abstract':
        tx(L,y+10,v,smallB,10.7,accent)
        y+=13
    elif key=='@result':
        a,b,c=v.split('|')
        rect(L,y,D,41,bg);rect(L,y,3,41,accent)
        tx(L+15,y+25,a.strip(),smallB,11,ink)
        tx(L+D*.43,y+26,b,'B',17,accent,'c')
        tx(R-14,y+25,c,small,10,ink,'r');y+=41
    elif key=='@board': diagram(v)
    elif key=='@slopes':
        tab=[['起点' if zh else 'From','按字母顺序指向其余各点的斜率' if zh else 'Slopes to the other points in label order']]
        tab+=[[a,' '.join(slope(direction(S[a],p)).replace('inf','V').rjust(6) for b,p in S.items() if a!=b)] for a in 'ABCDEHJ']
        table(tab,[.11,.89],16.4,9.45,True)
    elif key=='@pairs':
        tab=[['x / y',*T]]+[[x]+['']*i+['AC']+row.split() for i,(x,row) in enumerate(zip(T,witnesses))]
        table(tab,[1/9]*9,16.6,9.5,True);cap(v)
    elif key=='@roots':
        table([['长度 L' if zh else 'Length L',*range(5,14)],['首对数' if zh else 'Roots',98,84,87,16,20,25,30,36,336]],[.163]+[.093]*9,21,10)
        cap(v)
    elif key=='@counts':
        table([['规模','首对数','递归节点数','复算相符','解数'] if zh else ['Size','Roots','Recursive calls','Matched','Solutions'],
        ['≤ 10','634','9,825,948,956','634 / 634','0'],['11','732','112,029,537,861','732 / 732','0']], [.15,.14,.32,.22,.17],21,10)
        cap(v)
    elif key=='@eq':
        eq+=1
        number='('+str(eq)+')' if eq else ''
        items=[]
        for ix,bit in enumerate(re.split(r'(_[xy]|\[p∈[WR]\])',v)):
            if ix%2: items.append((bit.strip('_[]'),'X' if '∈' in bit else 'R',8.5,3))
            else:items.append((bit,'R',12,0))
        x=W/2-sum(width(t,f,z) for t,f,z,_ in items)/2
        for s,f,z,dy in items:
            tx(x,y+15+dy,s,f,z,ink)
            x+=width(s,f,z)
        tx(R-6,y+15,number,'A',10,muted,'r');y+=21
    elif key in ('@note','@run'):
        top=y;y+=3
        para(v,12,small,size-.35,(size-.35)*(1.54 if zh else 1.38),accent)
        y+=3;rect(L,top,2,y-top,accent)
    elif key=='@refs':
        tx(L,y+10,v,smallB,11,ink);y+=16
        for label,url in refs:
            top=y;para(label,0,'A',9.35,12,fg)
            tx(L+18,y+10,url,'A',9.25,accent);y+=16
            if draw:pdf.linkURL(url,(L,H-y,R,H-top),relative=0,thickness=0)
    elif key=='@disclose':
        para(v,0,small,9.3,13,muted)
    else: para(t)
    if draw and key not in ('@board','@slopes','@pairs','@roots','@counts'):
        if key=='@refs':md.extend(['## '+v,'']+['['+label.replace('[','').replace(']','')+']('+url+')\n' for label,url in refs])
        elif key=='@eq':md.extend(['> '+v+('   ('+str(eq)+')' if eq else ''),''])
        elif key=='@subtitle':md.extend([v,'','**Lin Chen**',''])
        elif key=='@result':md.extend(['**'+v.replace('|',' · ')+'**',''])
        elif key=='@new':md.extend(['## '+v,''])
        elif key=='##':md.extend([('### ' if t[3:5] not in ('1 ','1　') else '## ')+v,''])
        else:md.extend([v if key.startswith('@') else t,''])
for lang in ['zh','en']:
    zh=lang=='zh'
    body,bold,small,smallB=('C','CB','C','CB') if zh else ('R','B','A','AB')
    source=Path('paper-'+lang+'.txt').read_text(encoding='utf-8-sig')
    pages=[]
    for t in source.splitlines():
        if not t.strip():continue
        if t.startswith(('# ','@new ')):pages.append([])
        pages[-1].append(t)
    assert len(pages)==5
    md=[]
    pdf=Canvas(str(out/('Grid13-'+lang+'.pdf')),pagesize=A4)
    pdf.setTitle(pages[0][0][2:]);pdf.setAuthor('Lin Chen')
    pdf.setSubject('OEIS A277433 | a(13) = 12')
    for page,blocks in enumerate(pages,1):
        def render(gap):
            global y,eq
            y=59;eq={2:-1,3:0,4:1}.get(page,0)
            for i,t in enumerate(blocks):
                if i:y+=gap*(.23 if blocks[i-1].startswith('@abstract') else 1.16 if t.startswith('## ') else 1)
                block(t)
        draw=False
        size=12.2 if zh else 11.55
        while True:
            render(0);base=y
            render(1);weight=y-base
            gap=(771-base)/weight
            if gap>=6.3:break
            size-=.15
            if size<9.35:raise RuntimeError((lang,page,base,gap))
        draw=True
        label=blocks[0].partition(' ')[2]
        pdf.bookmarkPage(str(page));pdf.addOutlineEntry(label,str(page))
        tx(L,32,'离散几何    /    格点问题' if zh else 'DISCRETE GEOMETRY    /    LATTICE POINTS',smallB,9,accent)
        tx(R,32,'OEIS   A277433     /     13 × 13','AB',9,muted,'r')
        ln(L,43,R,43)
        render(min(gap,19))
        print(lang,page,'font',round(size,2),'gap',round(gap,2),'bottom',round(y))
        assert y<=772
        ln(L,790,R,790)
        tx(L,809,'Lin Chen','AB',9,ink)
        tx(W/2,809,'饱和无三点共线集' if zh else 'Maximal no-three-in-line sets',small,9,muted,'c')
        tx(R,809,f'{page}   /   5','AB',9,accent,'r')
        pdf.showPage()
    pdf.save()
    (out/'..' /('Grid13-'+lang+'.md')).write_text('\n'.join(md),encoding='utf-8')

