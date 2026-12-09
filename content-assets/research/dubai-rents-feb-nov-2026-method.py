import pandas as pd,sys,json
def load(p):
    df=pd.read_csv(p,dtype=str,encoding='utf-8-sig')
    for c in['CONTRACT_AMOUNT','ANNUAL_AMOUNT','ACTUAL_AREA','TOTAL_PROPERTIES']: df[c]=pd.to_numeric(df[c],errors='coerce')
    df['REG']=pd.to_datetime(df['REGISTRATION_DATE'],errors='coerce'); df['START']=pd.to_datetime(df['START_DATE'],errors='coerce'); df['END']=pd.to_datetime(df['END_DATE'],errors='coerce')
    df['SUB']=df['PROP_SUB_TYPE_EN'].fillna('').str.strip(); df['AREA']=df['AREA_EN'].fillna('').str.strip()
    df['days']=(df.END-df.START).dt.days
    return df
def clean(df,kind):
    d=df[(df.TOTAL_PROPERTIES==1)&(df.days.between(330,400))]
    if kind=='flat': d=d[d.SUB.isin(['Flat','Studio'])&d.ANNUAL_AMOUNT.between(12000,2000000)&d.ACTUAL_AREA.between(15,600)]
    else: d=d[(d.SUB=='Villa')&d.ANNUAL_AMOUNT.between(40000,5000000)&d.ACTUAL_AREA.between(60,3000)]
    return d
def summ(d,label):
    out={}
    for v in['New','Renewed']:
        x=d[d.VERSION_EN==v]; out[v]={'n':int(len(x)),'median':float(x.ANNUAL_AMOUNT.median()),'p25':float(x.ANNUAL_AMOUNT.quantile(.25)),'p75':float(x.ANNUAL_AMOUNT.quantile(.75)),'psm':float((x.ANNUAL_AMOUNT/x.ACTUAL_AREA).median())}
    print(label,json.dumps(out))
if __name__=='__main__':
    df=load(sys.argv[1]); print('rows',len(df))
    for k in['flat','villa']:
        d=clean(df,k); summ(d,k.upper()+' all Dubai'); summ(d[d.IS_FREE_HOLD_EN=='Free Hold'],k.upper()+' freehold')
        n=d[d.VERSION_EN=='New']; g=n.groupby('AREA').ANNUAL_AMOUNT.agg(['count','median']); g['psm']=(n.ANNUAL_AMOUNT/n.ACTUAL_AREA).groupby(n.AREA).median()
        print(g.sort_values('count',ascending=False).head(22).round(0).to_string())
        if k=='flat':
            bands=pd.cut(n.ACTUAL_AREA,[15,45,75,115,170,600]); print(n.groupby(bands,observed=True).ANNUAL_AMOUNT.agg(['count','median']).to_string())
