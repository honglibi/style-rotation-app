import urllib.request, json, datetime, os
def get(url,ref=None):
    h={'User-Agent':'Mozilla/5.0'}
    if ref: h['Referer']=ref
    return urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=30).read().decode('utf-8','ignore')
end=datetime.date.today(); start=end-datetime.timedelta(days=2400)
d=json.loads(get(f"https://www.csindex.com.cn/csindex-home/perf/index-perf?indexCode=930955&startDate={start:%Y%m%d}&endDate={end:%Y%m%d}"))
div={r['tradeDate'][:4]+'-'+r['tradeDate'][4:6]+'-'+r['tradeDate'][6:]:r['close'] for r in d['data']}
k=json.loads(get("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol=sz399673&scale=240&ma=no&datalen=1600",'https://finance.sina.com.cn'))
cy={r['day']:float(r['close']) for r in k}
dates=sorted(set(cy)&set(div)); rows=[]
for i,dt in enumerate(dates):
    ratio=cy[dt]/div[dt]; prev=cy[dates[i-1]]/div[dates[i-1]] if i else ratio
    rows.append({'date':dt,'chinext50':round(cy[dt],2),'dividend':round(div[dt],2),'ratio':round(ratio,4),'change_pct':round((ratio/prev-1)*100,2)})
json.dump({'updated':dates[-1],'rows':rows},open(os.path.join(os.path.dirname(__file__),'..','data.json'),'w'),ensure_ascii=False)
print(dates[-1],rows[-1],len(rows))
