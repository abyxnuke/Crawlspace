from flask import Flask, jsonify, send_from_directory
import requests, os, time
from datetime import datetime, timezone

app = Flask(__name__, static_folder='static')
HEADERS = {'User-Agent': 'Crawlspace research dashboard contact admin@example.com', 'Accept': 'application/json'}

@app.get('/')
def home():
    return send_from_directory('static', 'index.html')

@app.get('/api/market')
def market():
    out = {'btc': None, 'gold': None, 'updated': datetime.now(timezone.utc).isoformat()}
    try:
        r = requests.get('https://api.binance.com/api/v3/ticker/24hr', params={'symbol':'BTCUSDT'}, timeout=8, headers=HEADERS)
        r.raise_for_status(); d = r.json()
        out['btc'] = {'price': float(d['lastPrice']), 'change': float(d['priceChangePercent']), 'high': float(d['highPrice']), 'low': float(d['lowPrice'])}
    except Exception as e: out['btc_error'] = str(e)
    try:
        r = requests.get('https://query1.finance.yahoo.com/v8/finance/chart/XAUUSD=X', params={'range':'1d','interval':'5m'}, timeout=8, headers=HEADERS)
        r.raise_for_status(); d = r.json()['chart']['result'][0]; meta = d['meta']; q = d['indicators']['quote'][0]
        vals = [x for x in q.get('close',[]) if x is not None]
        prev = meta.get('chartPreviousClose') or meta.get('previousClose') or (vals[0] if vals else None)
        price = meta.get('regularMarketPrice') or (vals[-1] if vals else None)
        out['gold'] = {'price': float(price) if price is not None else None, 'change': ((float(price)/float(prev))-1)*100 if price and prev else None, 'high': meta.get('regularMarketDayHigh'), 'low': meta.get('regularMarketDayLow'), 'feed':'Yahoo Finance; may be delayed'}
    except Exception as e: out['gold_error'] = str(e)
    return jsonify(out)

@app.get('/api/sec')
def sec():
    try:
        r = requests.get('https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&count=25&output=atom', headers={'User-Agent':'Crawlspace Research contact admin@example.com','Accept':'application/atom+xml'}, timeout=10)
        r.raise_for_status()
        import xml.etree.ElementTree as ET
        root = ET.fromstring(r.text); ns={'a':'http://www.w3.org/2005/Atom'}; items=[]
        for entry in root.findall('a:entry', ns)[:20]:
            link=entry.find('a:link',ns); title=entry.findtext('a:title', default='SEC filing', namespaces=ns); updated=entry.findtext('a:updated', default='', namespaces=ns)
            items.append({'title':title,'url':link.attrib.get('href','#') if link is not None else '#','updated':updated})
        return jsonify({'items':items,'updated':datetime.now(timezone.utc).isoformat()})
    except Exception as e: return jsonify({'items':[],'error':str(e)})

@app.get('/health')
def health(): return jsonify({'ok':True,'service':'Crawlspace'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
