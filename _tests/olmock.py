"""Stand-in Ollama for headless tests: answers /api/version, /api/ps, /api/tags, /api/chat (NDJSON stream)."""
import json, re
H={'Access-Control-Allow-Origin':'*','Content-Type':'application/json'}
MODELS=[('qwen3:14b',9_300_000_000),('llama3.1:8b',4_900_000_000),('gemma3:4b',3_300_000_000)]
CALLS=[]
def stream(obj, chunks=6):
    txt=json.dumps(obj)
    n=max(1,len(txt)//chunks)
    parts=[txt[i:i+n] for i in range(0,len(txt),n)]
    out=''.join(json.dumps({'message':{'role':'assistant','content':p},'done':False})+'\n' for p in parts)
    out+=json.dumps({'message':{'role':'assistant','content':''},'done':True,'eval_count':len(parts)*7})+'\n'
    return out
def answer(body):
    fmt=body.get('format') or {}
    props=(fmt.get('properties') or {}) if isinstance(fmt,dict) else {}
    user=body['messages'][-1]['content']
    try: u=json.loads(user)
    except Exception: u={}
    if 'alternatives' in props:
        line=u.get('line','line')
        return {'alternatives':[f'{line} (take two)','A plainer way to say it','Gas receipt on the passenger seat']}
    if 'traits' in props:
        return {'traits':[{'label':'Genre & era','text':'Late-70s heartland rock.','styleTag':'late-70s heartland rock'},{'label':'Signature instruments','text':'Organ and sax.','styleTag':'hammond organ, tenor sax'}]}
    if 'titleAlts' in props:
        return {'title':'Rust on the Radio','titleAlts':['Passenger Side','Station That Died','Mile Marker Ninety'],
          'style':{'genre':'heartland rock','era':'late 70s','mood':'bittersweet, driving','instruments':['jangling electric guitar','hammond organ','pedal steel'],'production':'live room, warm tape','bpm':112},
          'exclude':['autotune','trap hi-hats'],'sectionCues':[{'section':'Chorus','cue':'full band lift'}],
          'suggestions':[{'kind':'Lyric','title':'Sharper image','section':'Verse 1','line':2,'from':'','to':'Mile ninety and nobody there'}],
          'sliders':{'weirdness':40,'styleInfluence':70,'reason':'Keep it close to the tags'},'edits':[{'kind':'Section edit','text':'Verse 2: rougher live vocal'}]}
    if 'sections' in props and 'title' in props:
        return {'title':'Off the Air','style':{'genre':'heartland rock','mood':'bittersweet','instruments':['electric guitar','hammond organ','pedal steel'],'production':'live room, tape','bpm':108},
          'sections':[{'name':'Verse 1','lines':['Dashboard glow and a two-lane prayer','Mile marker ninety, nobody there','Your old cassette with the label peeled','Still singing truths the highway sealed']},
                      {'name':'Chorus','lines':['There is rust on the radio','Static where your voice would go','I keep the dial on a station that died','Rust on the radio, passenger side']},
                      {'name':'Verse 2','lines':['Gas station coffee in a borrowed coat','Your sister\'s number on a gas receipt','Headlights cut the dark in two','The dark stays the same shade of you']},
                      {'name':'Chorus','lines':['There is rust on the radio','Static where your voice would go','I keep the dial on a station that died','Rust on the radio, passenger side']},
                      {'name':'Bridge','lines':['Somewhere past the county line','The needle drifts and so do I']},
                      {'name':'Chorus','lines':['There is rust on the radio','Static where your voice would go','I keep the dial on a station that died','Rust on the radio, passenger side']}]}
    if 'sections' in props:
        out=[]
        for s in u.get('sections',[]):
            if not s.get('rewrite'): continue
            lines=s.get('lines') or []
            if not lines: lines=['A brand new line for '+s['name'],'And another one to follow']
            else: lines=[l+' (reworked)' if i==0 else l for i,l in enumerate(lines)]
            out.append({'id':s['id'],'lines':lines})
        return {'sections':out}
    return {}
def install(page, mode='ready', delay=0):
    """mode: ready | blocked | missing | nomodel"""
    async def handle(route, request):
        url=request.url; path=re.sub(r'^https?://[^/]+','',url)
        if mode=='missing': return await route.abort('connectionrefused')
        if mode=='blocked':
            # Ollama refuses the page's CORS request; the app's no-cors probe that follows gets an answer
            install.n=getattr(install,'n',0)+1
            if install.n%2==1: return await route.abort('failed')
            return await route.fulfill(status=200,body='{}')
        if path.startswith('/api/version'): return await route.fulfill(status=200,headers=H,body=json.dumps({'version':'0.12.6'}))
        if path.startswith('/api/ps'): return await route.fulfill(status=200,headers=H,body=json.dumps({'models':[{'name':'qwen3:14b'}] if mode=='ready' else []}))
        if path.startswith('/api/tags'): return await route.fulfill(status=200,headers=H,body=json.dumps({'models':[] if mode=='nomodel' else [{'name':n,'size':z} for n,z in MODELS]}))
        if path.startswith('/api/chat'):
            body=json.loads(request.post_data or '{}'); CALLS.append(body)
            if delay:
                import asyncio; await asyncio.sleep(delay)
            return await route.fulfill(status=200,headers={**H,'Content-Type':'application/x-ndjson'},body=stream(answer(body)))
        if path.startswith('/api/generate'): return await route.fulfill(status=200,headers=H,body='{}')
        return await route.fulfill(status=404,headers=H,body='{}')
    return handle
