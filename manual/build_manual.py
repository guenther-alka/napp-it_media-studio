# -*- coding: utf-8 -*-
import sys, os, importlib
BASE=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'
sys.path.insert(0,BASE)
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Table, TableStyle,
                                Image, KeepTogether, Preformatted, NextPageTemplate, CondPageBreak, Flowable)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.fonts import addMapping
from PIL import Image as PI

D=BASE+'fonts/'
pdfmetrics.registerFont(TTFont('Sans',D+'DejaVuSans.ttf'));pdfmetrics.registerFont(TTFont('Sans-B',D+'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Sans-I',D+'DejaVuSans-Oblique.ttf'));pdfmetrics.registerFont(TTFont('Sans-BI',D+'DejaVuSans-BoldOblique.ttf'))
pdfmetrics.registerFont(TTFont('Mono',D+'DejaVuSansMono.ttf'))
addMapping('Sans',0,0,'Sans');addMapping('Sans',1,0,'Sans-B');addMapping('Sans',0,1,'Sans-I');addMapping('Sans',1,1,'Sans-BI')

lang=sys.argv[1]; C=importlib.import_module('content_'+lang)
REL=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','VERSION')).read().strip()   # number of the image: file names and cover
def _r(x):
    if isinstance(x,str): return x.replace('media-studio.usb','media-studio-'+REL+'.usb').replace('media-studio.iso','media-studio-'+REL+'.iso').replace('media-studio.sha256','media-studio-'+REL+'.sha256').replace('@VERSION@',REL)
    return type(x)(_r(i) for i in x) if isinstance(x,(list,tuple)) else x
C.B[:]=_r(C.B); C.VERSION=_r(C.VERSION)
OUT=sys.argv[2]
ACC=colors.HexColor('#2b3a4a'); ACC2=colors.HexColor('#2563eb'); LIGHT=colors.HexColor('#eef2f7')
st=dict(
 p=ParagraphStyle('p',fontName='Sans',fontSize=9.5,leading=13.6,spaceAfter=5,allowWidows=0,allowOrphans=0),
 cell=ParagraphStyle('cell',fontName='Sans',fontSize=8.6,leading=11.4),
 cellh=ParagraphStyle('cellh',fontName='Sans-B',fontSize=8.6,leading=11.4,textColor=colors.white),
 li=ParagraphStyle('li',fontName='Sans',fontSize=9.5,leading=13.4,spaceAfter=2.5),
 h1=ParagraphStyle('h1',fontName='Sans-B',fontSize=17,leading=21,textColor=ACC,spaceBefore=30,spaceAfter=9),
 tochead=ParagraphStyle('tochead',fontName='Sans-B',fontSize=17,leading=21,textColor=ACC,spaceAfter=8),
 part=ParagraphStyle('part',fontName='Sans-B',fontSize=21,leading=26,textColor=ACC2,spaceBefore=6,spaceAfter=8,keepWithNext=1),
 h2=ParagraphStyle('h2',fontName='Sans-B',fontSize=12,leading=15,textColor=ACC2,spaceBefore=20,spaceAfter=6),
 cap=ParagraphStyle('cap',fontName='Sans-I',fontSize=8,leading=10,textColor=colors.HexColor('#666666'),alignment=TA_CENTER,spaceAfter=8),
 note=ParagraphStyle('note',fontName='Sans',fontSize=9,leading=12.6,backColor=colors.HexColor('#fff7e0'),borderColor=colors.HexColor('#e6c200'),borderWidth=0.6,borderPadding=6,spaceBefore=12,spaceAfter=14),
 code=ParagraphStyle('code',fontName='Mono',fontSize=8,leading=10.6,backColor=colors.HexColor('#f3f4f6'),borderColor=colors.HexColor('#d0d5dd'),borderWidth=0.5,borderPadding=5,spaceBefore=9,spaceAfter=13,leftIndent=6,rightIndent=6),
)
class Doc(BaseDocTemplate):
    def beforeDocument(self):
        self._tocn=0
    def afterFlowable(self,f):
        if isinstance(f,Paragraph):
            n=f.style.name
            lv={'part':0,'h1':1,'h2':2}.get(n)
            if lv is not None:
                self._tocn=getattr(self,'_tocn',0)+1
                key='toc%d'%self._tocn
                self.canv.bookmarkPage(key)
                self.notify('TOCEntry',(lv,f.getPlainText(),self.page,key))
def footer(c,doc):
    c.saveState();c.setFont('Sans',7.5);c.setFillColor(colors.HexColor('#777777'))
    c.drawString(2*cm,1.2*cm,C.FOOT+' · '+C.VERSION.split('·')[0].strip());c.drawRightString(A4[0]-2*cm,1.2*cm,'%s %d'%(C.PAGE,doc.page))
    c.setStrokeColor(colors.HexColor('#cccccc'));c.line(2*cm,1.6*cm,A4[0]-2*cm,1.6*cm);c.restoreState()
def cover(c,doc):
    c.saveState();w,h=A4
    c.setFillColor(ACC);c.rect(0,h-11.5*cm,w,11.5*cm,stroke=0,fill=1)
    c.setFillColor(colors.white);c.setFont('Sans-B',32);c.drawString(2.5*cm,h-5.6*cm,C.TITLE)
    c.setFont('Sans',26);c.drawString(2.5*cm,h-7.4*cm,C.SUBTITLE)
    c.setFont('Sans',11);
    import textwrap
    y=h-9.3*cm
    for ln in textwrap.wrap(C.TAGLINE,70,break_on_hyphens=False):
        c.drawString(2.5*cm,y,ln);y-=0.6*cm
    c.setFillColor(colors.HexColor('#444444'));c.setFont('Sans',11);c.drawString(2.5*cm,h-13*cm,C.VERSION)
    c.setFont('Sans',9);c.setFillColor(colors.HexColor('#777777'))
    c.drawString(2.5*cm,2.2*cm,'napp-it.org')
    c.restoreState()
doc=Doc(OUT,pagesize=A4,leftMargin=2*cm,rightMargin=2*cm,topMargin=1.8*cm,bottomMargin=2.1*cm,title=C.TITLE+' '+C.SUBTITLE,author='napp-it.org',subject='napp-it media-studio')
fr=Frame(2*cm,2.1*cm,A4[0]-4*cm,A4[1]-3.9*cm,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='cover',frames=[fr],onPage=cover),PageTemplate(id='body',frames=[fr],onPage=footer)])
W=17*cm
story=[NextPageTemplate('body'),PageBreak()]
toc=TableOfContents();toc.levelStyles=[ParagraphStyle('t0',fontName='Sans-B',fontSize=10.5,leading=14,spaceBefore=6,textColor=ACC2),ParagraphStyle('t1',fontName='Sans-B',fontSize=9.5,leading=13,spaceBefore=2,leftIndent=10),ParagraphStyle('t2',fontName='Sans',fontSize=8.5,leading=10.6,leftIndent=24)]
story+=[Paragraph(C.TOC,st['tochead']),toc,PageBreak()]
def img(name):
    f=BASE+'img/%s_%s.png'%(name,lang)
    w,h=PI.open(f).size; iw=W; ih=W*h/w
    i=Image(f,iw,ih); i.hAlign='CENTER'
    t=Table([[i]],colWidths=[W+4]);t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),0.6,colors.HexColor('#b8c0cc')),('LEFTPADDING',(0,0),(-1,-1),1),('RIGHTPADDING',(0,0),(-1,-1),1),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]));return t
class Fig(Flowable):
    # picture with caption; shrinks to 78 % at most when it would just miss the page
    MIN=0.78
    def __init__(self,f,cap,size=1.0):   # size: part of the page width, for pictures of small dialogs
        Flowable.__init__(self); self.f=f; w,h=PI.open(f).size; self.r=h/w; self.cap=Paragraph(cap,st['cap'])
        self.spaceBefore=8; self.spaceAfter=12; self.size=size; self.MIN=Fig.MIN*size
    def figh(self,k): return W*k*self.r+6+self.cap.wrap(W,1000)[1]
    def wrap(self,aw,ah):
        self.k=self.size; h=self.figh(self.k)
        if h>ah:
            k=(ah-6-self.cap.wrap(W,1000)[1])/(W*self.r)
            if k>=self.MIN: self.k=k-0.001
        self.width=W; self.height_=self.figh(self.k); return W,self.height_
    def draw(self):
        c=self.canv; w=W*self.k; h=w*self.r; x=(W-w)/2; ch=self.cap.wrap(W,1000)[1]
        c.drawImage(self.f,x,ch+6,w,h,mask='auto'); c.setStrokeColor(colors.HexColor('#b8c0cc')); c.setLineWidth(0.6); c.rect(x-1,ch+5,w+2,h+2)
        self.cap.drawOn(c,0,0)
def bullets(items,num=False):
    out=[]
    for k,t in enumerate(items):
        out.append(Table([[Paragraph(('%d.'%(k+1)) if num else '•',ParagraphStyle('b',parent=st['li'],alignment=TA_LEFT)),Paragraph(t,st['li'])]],colWidths=[0.6*cm,W-0.6*cm],style=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),2),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    return out
for bi,b in enumerate(C.B):
    k=b[0]; n0=len(story)
    if k=='part':
        story+=[PageBreak(),Spacer(1,3*cm),Paragraph(b[1],st['part']),Paragraph(b[2],st['p']),PageBreak()]
    elif k=='h1': story.append(Paragraph(b[1],st['h1']))
    elif k=='h2': story.append(Paragraph(b[1],st['h2']))
    elif k=='p': story.append(Paragraph(b[1],st['p']))
    elif k=='ul': l=bullets(b[1]);l[-1].spaceAfter=7;story+=l
    elif k=='ol': l=bullets(b[1],True);l[-1].spaceAfter=7;story+=l
    elif k=='code':
        cl=b[1].split('\n'); mx=max(len(x) for x in cl); cs=st['code']; room=W-22
        fz=min(8,room/(mx*0.6021)) if mx else 8
        if fz<6.6:
            fz=6.6; n_=int(room/(fz*0.6021)); import textwrap
            cl=[y for x in cl for y in ([x] if len(x)<=n_ else textwrap.wrap(x,n_,subsequent_indent='    ',break_long_words=False,break_on_hyphens=False,drop_whitespace=False))]
        if fz<8: cs=ParagraphStyle('code_s',parent=cs,fontSize=fz,leading=fz*1.32)
        story.append(Preformatted('\n'.join(cl),cs))
    elif k=='note': story.append(Paragraph(b[1],st['note']))
    elif k=='pb': story.append(PageBreak())
    elif k=='img':
        f=BASE+'img/%s_%s.png'%(b[1],lang); own=os.path.exists(f)   # no picture in this language: the German one with a hint
        story.append(Fig(f if own else BASE+'img/%s_de.png'%b[1],b[2]+('' if own else ' (German user interface)'),b[3] if len(b)>3 else 1.0))
    elif k=='img2':
        fs=[BASE+'img/%s_%s.png'%(n,lang) for n in (b[1],b[2])]
        ims=[]
        for f in fs:
            w,h=PI.open(f).size;iw=6.4*cm;ims.append(Image(f,iw,iw*h/w))
        t=Table([ims],colWidths=[7.2*cm,7.2*cm],hAlign='CENTER');t.setStyle(TableStyle([('BOX',(0,0),(0,0),0.6,colors.HexColor('#b8c0cc')),('BOX',(1,0),(1,0),0.6,colors.HexColor('#b8c0cc')),('ALIGN',(0,0),(-1,-1),'CENTER')]))
        story.append(KeepTogether([t,Paragraph(b[3],st['cap'])]))
    elif k=='table':
        rows=b[1];cw=[x*cm*min(1,17/sum(b[2])) for x in b[2]]
        data=[[Paragraph(c,st['cellh'] if i==0 else st['cell']) for c in r] for i,r in enumerate(rows)]
        t=Table(data,colWidths=cw,repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),ACC),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#c5ccd6')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT]),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5)]))
        t.spaceBefore=6;t.spaceAfter=12;story.append(t)
    else: raise SystemExit('unknown '+k)
    for f in story[n0:]: f._k=k; f._txt=b[1] if k in ('p','h1','h2') else ''
# page breaks: a heading or a lead-in line stays with enough of what follows
FH=A4[1]-3.9*cm
def ht(f): return f.wrap(W,100000)[1]
def tabmin(t):
    h=ht(t); rh=t._rowHeights
    if h<=6.5*cm: return h
    s_=0
    for n_,x in enumerate(rh):
        s_+=x
        if n_>=2 and s_>=4*cm: break
    return s_
def need(i,goal):
    tot=0; last=0; seen=False
    while i<len(story):
        f=story[i]; k=getattr(f,'_k',None)
        if k is None or isinstance(f,PageBreak): break
        if k in ('h1','h2') and seen: return max(tot,goal)
        if k not in ('h1','h2'): seen=True
        g=max(last,getattr(f,'getSpaceBefore',lambda:0)() or 0)
        if isinstance(f,Fig): return tot+g+f.figh(f.MIN)+1
        if k=='table': return tot+g+tabmin(f)
        if isinstance(f,KeepTogether): return min(FH,tot+g+sum(ht(x) for x in f._content))
        h=ht(f); lead=k in ('h1','h2') or islead(i)
        if not lead and tot+g+h>=goal: return goal if k in ('p','ul','ol') else tot+g+h
        tot+=g+h; last=f.getSpaceAfter() or 0; i+=1
    return tot
def islead(i):
    # short line that introduces the next block (a line all in bold also before text): ends with a colon or is all bold, or stands right before a table or picture
    f=story[i]
    if getattr(f,'_k',None)!='p' or i+1>=len(story): return False
    n_=story[i+1]; nk=getattr(n_,'_k',None); tx=f._txt.strip(); short=ht(f)<=3*13.6+1
    if nk=='p' and tx.startswith('<b>') and tx.endswith('</b>') and tx.count('<b>')==1 and ht(f)<=13.6+1: return True
    return nk in ('table','img','img2','ul','ol','code','note') and short and (nk in ('table','img','img2') or tx.endswith((':',':</b>','</b>')) or (tx.startswith('<b>') and ht(f)<=13.6+1))
new=[]
for i,f in enumerate(story):
    k=getattr(f,'_k',None); prev=getattr(story[i-1],'_k',None) if i else None
    if k in ('h1','h2') and prev not in ('h1',):
        new.append(CondPageBreak(min(FH-1,need(i,(9 if k=='h1' else 5.5)*cm))))
    elif prev not in ('h1','h2'):
        if islead(i) and not (i and islead(i-1)): new.append(CondPageBreak(min(FH-1,need(i,2.6*cm))))
        elif k=='table' and not islead(i-1): new.append(CondPageBreak(min(FH-1,tabmin(f))))
    new.append(f)
story=new
doc.multiBuild(story)
print('ok',OUT)
