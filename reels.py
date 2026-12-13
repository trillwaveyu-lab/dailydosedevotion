import argparse, json, os, subprocess, tempfile, wave, textwrap, hashlib, time
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
import urllib.request, urllib.parse, urllib.error

FONT='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'
PALETTES=[('#101010','#d5c6a2'),('#151a23','#c4d5e8'),('#21181a','#e0b9ae'),('#17201b','#b8d1bd'),('#211b2b','#d5c3e8')]
def run(*args): subprocess.run(args,check=True,stdout=subprocess.DEVNULL)
def render(day, out):
    out.mkdir(parents=True,exist_ok=True)
    run('python','bible.py')
    run('python','devotion.py','--date',day,'--slot','3','--count','1')
    post=json.loads(Path('output/posts.json').read_text())[0]
    verse=json.loads(Path('bible.json').read_text())[post['reference']]
    reflection=post['caption'].split('\n\n')[1]
    post['caption']=post['reference']+' | Douay-Rheims\n\n'+reflection+'\n\n#DailyDoseDevotion #Catholic #Scripture #CatholicReels'
    bg,accent=PALETTES[int(hashlib.sha256(day.encode()).hexdigest(),16)%5]
    with tempfile.TemporaryDirectory() as td:
        t=Path(td); clips=[]
        sections=[('SACRED SCRIPTURE',post['reference']+'. '+verse)]
        import re
        sections += [('REFLECTION',s) for s in re.split(r'(?<=[.!?])\s+',reflection) if s.strip()]
        for i,(heading,words) in enumerate(sections):
            wav=t/f'{i}.wav'; png=t/f'{i}.png'; mp4=t/f'{i}.mp4'
            run('espeak','-v','en-us','-s','145','-w',str(wav),words)
            with wave.open(str(wav)) as w: duration=w.getnframes()/w.getframerate()+0.65
            im=Image.new('RGB',(1080,1920),bg); d=ImageDraw.Draw(im)
            d.rectangle((55,55,1025,1865),outline=accent,width=2)
            d.line((540,250,540,390),fill=accent,width=6); d.line((495,295,585,295),fill=accent,width=6)
            d.text((540,475),heading,font=ImageFont.truetype(FONT,42),fill=accent,anchor='mm')
            for size in range(66,27,-2):
                f=ImageFont.truetype(FONT,size); lines=[]; line=''
                for word in words.split():
                    trial=(line+' '+word).strip()
                    if line and d.textlength(trial,font=f)>820: lines.append(line);line=word
                    else: line=trial
                lines.append(line)
                if len(lines)*size*1.4<900: break
            y=960-len(lines)*size*1.4/2
            for line in lines: d.text((540,y),line,font=f,fill='#f4f2ed',anchor='mt'); y+=size*1.4
            d.text((540,1550),'DAILY DOSE DEVOTION',font=ImageFont.truetype(FONT,30),fill=accent,anchor='mm'); im.save(png)
            run('ffmpeg','-loglevel','error','-y','-loop','1','-i',str(png),'-i',str(wav),'-vf',f"scale=2160:3840,zoompan=z='min(1.025,1+on*0.00004)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,fade=t=in:d=0.2",'-af','apad','-t',str(duration),'-c:v','libx264','-preset','ultrafast','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2',str(mp4)); clips.append(mp4)
        listing=t/'list.txt'; listing.write_text(''.join(f"file '{p}'\n" for p in clips))
        run('ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-c','copy','-movflags','+faststart',str(out/'reel.mp4'))
    (out/'reel.json').write_text(json.dumps(post,indent=2))

def api(path,token,data=None,host='https://graph.facebook.com',headers=None):
    version=os.environ['META_GRAPH_VERSION']; url=f'{host}/{version}/{path}'
    h={'Authorization':'Bearer '+token,**(headers or {})}
    req=urllib.request.Request(url,data=None if data is None else urllib.parse.urlencode(data).encode(),headers=h)
    try:
        with urllib.request.urlopen(req,timeout=120) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: err=json.loads(e.read()).get('error',{})
        except ValueError: err={}
        raise RuntimeError(f'Meta HTTP {e.code}; code={err.get("code")}; subcode={err.get("error_subcode")}') from None

def publish(day,out,url):
    ledger=Path('reels_published.json'); state=json.loads(ledger.read_text()) if ledger.exists() else {}; entry=state.setdefault(day,{})
    caption=json.loads((out/'reel.json').read_text())['caption']; failures=[]
    for platform in os.environ.get('META_TARGETS','facebook,instagram').split(','):
        platform=platform.strip()
        if platform in entry: continue
        try:
            if platform=='instagram':
                token=os.environ['IG_ACCESS_TOKEN']; uid=os.environ['IG_USER_ID']
                cid=api(uid+'/media',token,{'media_type':'REELS','video_url':url,'caption':caption,'share_to_feed':'true'})['id']
                for _ in range(40):
                    status=api(cid+'?fields=status_code',token)['status_code']
                    if status=='FINISHED': break
                    if status in ('ERROR','EXPIRED'): raise RuntimeError('Instagram processing '+status)
                    time.sleep(15)
                else: raise RuntimeError('Instagram processing timeout')
                result=api(uid+'/media_publish',token,{'creation_id':cid})
            elif platform=='facebook':
                token=os.environ['FB_PAGE_TOKEN']; path=os.environ['FB_PAGE_ID']+'/video_reels'
                start=api(path,token,{'upload_phase':'start'}); vid=start['video_id']
                upload=urllib.request.Request(start['upload_url'],data=b'',headers={'Authorization':'OAuth '+token,'file_url':url},method='POST')
                with urllib.request.urlopen(upload,timeout=120) as r:
                    if not json.load(r).get('success'): raise RuntimeError('Facebook upload unsuccessful')
                result=api(path,token,{'upload_phase':'finish','video_id':vid,'video_state':'PUBLISHED','description':caption})
                if not result.get('success'): raise RuntimeError('Facebook finish unsuccessful')
                result={'id':vid,'accepted':True}
            else: raise ValueError('Unknown platform')
            entry[platform]=result; ledger.write_text(json.dumps(state,indent=2)+'\n'); print(platform,'accepted')
        except Exception as e:
            print(platform,'failed:',type(e).__name__,str(e) if isinstance(e,RuntimeError) else 'request failed'); failures.append(platform)
    if failures: raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['render','publish']);p.add_argument('--day',required=True);p.add_argument('--out',required=True);p.add_argument('--url');a=p.parse_args(); out=Path(a.out)
    if a.mode=='render': render(a.day,out)
    else: publish(a.day,out,a.url)
