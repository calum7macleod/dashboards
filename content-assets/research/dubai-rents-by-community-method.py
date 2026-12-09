import pandas as pd,sys,json,numpy as np
sys.path.insert(0,'.')
from an2 import load,clean
A=load(sys.argv[1]); B=load(sys.argv[2])
def tag(d):
    d=d.copy(); d['PR']=d.PROJECT_EN.fillna('').str.upper(); d['LM']=d.NEAREST_LANDMARK_EN.fillna('')
    c=pd.Series('',index=d.index)
    m={'Al Wasl':'City Walk','Madinat Hind 4':'DAMAC Hills 2','Al Yelayiss 2':'Town Square','Madinat Al Mataar':'Dubai South','Um Suqaim Third':'MJL','Al Hebiah Fourth':'Dubai Sports City','Al Thanyah Fifth':'Jumeirah Lakes Towers','Al Hebiah Third':'DAMAC Hills','Marsa Dubai':'Dubai Marina','Al Thanyah Third':'The Greens','Al Barsha South Fourth':'JVC','Al Barsha South Fifth':'JVT','Business Bay':'Business Bay','Al Khairan First':'Creek Harbour','Palm Jumeirah':'Palm Jumeirah','Burj Khalifa':'Downtown Dubai','Hadaeq Sheikh Mohammed Bin Rashid':'Dubai Hills','Nad Al Shiba First':'Meydan'}
    for k,v in m.items(): c[d.AREA==k]=v
    c[(d.AREA=='Jabal Ali First')&(d.LM=='Expo 2020 Site')]='Al Furjan'
    mk=d.AREA=='Al Merkadh'; c[mk&d.PR.str.contains('SOBHA')]='Sobha Hartland'; c[mk&d.PR.str.contains('AZIZI RIVIERA')]='Meydan'
    d['J']=c; return d
bins=[15,45,75,115,170,600]
def table(kind,minn):
    a=tag(clean(A,kind)); b=tag(clean(B,kind)); a=a[(a.VERSION_EN=='New')&(a.J!='')]; b=b[(b.VERSION_EN=='New')&(b.J!='')]
    rows=[]
    for j in sorted(set(a.J)|set(b.J)):
        x=a[a.J==j]; y=b[b.J==j]
        if len(x)<minn or len(y)<minn: rows.append((j,len(x),len(y),None,None,None,None,None)); continue
        med=100*(y.ANNUAL_AMOUNT.median()/x.ANNUAL_AMOUNT.median()-1); psm=100*((y.ANNUAL_AMOUNT/y.ACTUAL_AREA).median()/(x.ANNUAL_AMOUNT/x.ACTUAL_AREA).median()-1)
        adj=None
        if kind=='flat':
            num=den=0
            for lo,hi in zip(bins[:-1],bins[1:]):
                xx=x[(x.ACTUAL_AREA>lo)&(x.ACTUAL_AREA<=hi)]; yy=y[(y.ACTUAL_AREA>lo)&(y.ACTUAL_AREA<=hi)]
                if len(xx)>=8 and len(yy)>=8:
                    w=len(xx)+len(yy); num+=w*(yy.ANNUAL_AMOUNT.median()/xx.ANNUAL_AMOUNT.median()-1); den+=w
            adj=100*num/den if den else None
        rows.append((j,len(x),len(y),x.ANNUAL_AMOUNT.median(),y.ANNUAL_AMOUNT.median(),med,psm,adj))
    t=pd.DataFrame(rows,columns=['area','n_feb','n_nov','med_feb','med_nov','med%','psm%','sizeadj%']); return t
for kind,minn in(('flat',40),('villa',20)):
    t=table(kind,minn); print(kind); print(t.sort_values('sizeadj%' if kind=='flat' else 'med%',ascending=False).round(1).to_string(index=False)); t.to_json(f'jake_{kind}.json',orient='records')
