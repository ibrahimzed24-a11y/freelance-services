import subprocess,json,time,base64,sys,urllib.request,websocket
def run(urls,outdir,w=390,h=844,probe=None,full=False):
    p=subprocess.Popen(['google-chrome','--headless=new','--disable-gpu','--no-sandbox','--remote-debugging-port=9333','--hide-scrollbars','--force-prefers-reduced-motion','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(2)
    tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9333/json'))
    ws=websocket.create_connection([t for t in tabs if t['type']=='page'][0]['webSocketDebuggerUrl'],timeout=30)
    i=[0]
    def call(m,**pa):
        i[0]+=1; ws.send(json.dumps({'id':i[0],'method':m,'params':pa}))
        while True:
            r=json.loads(ws.recv())
            if r.get('id')==i[0]: return r.get('result',{})
    call('Emulation.setDeviceMetricsOverride',width=w,height=h,deviceScaleFactor=2,mobile=True)
    res={}
    for name,u in urls:
        call('Page.navigate',url=u); time.sleep(2.2)
        if probe: res[name]=call('Runtime.evaluate',expression=probe,returnByValue=True).get('result',{}).get('value')
        pa={'format':'png'}
        if full:
            hh=call('Runtime.evaluate',expression='document.documentElement.scrollHeight',returnByValue=True)['result']['value']
            pa.update(captureBeyondViewport=True,clip={'x':0,'y':0,'width':w,'height':hh,'scale':1})
        d=call('Page.captureScreenshot',**pa)['data']
        open(f'{outdir}/{name}.png','wb').write(base64.b64decode(d))
    p.terminate(); return res
