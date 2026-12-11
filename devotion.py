import argparse, json, random
from datetime import date, timedelta
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/'config.json').read_text())
FONT='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'
def easter(y):
 a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451;n=h+l-7*m+114
 return date(y,n//31,n%31+1)
def occasion(day):
 e=easter(day.year)
 if day==e+timedelta(days=49): return 'pentecost'
 if day==e: return 'easter'
 if day.month==12 and day.day==25: return 'christmas'
 if day==e-timedelta(days=46) or day==e-timedelta(days=2): return 'lent'
 christmas=date(day.year,12,25); advent=christmas-timedelta(days=(christmas.weekday()+1)%7 or 7)-timedelta(days=21)
 if day==advent: return 'advent'
 return None
def render(ref,verse,path,border=None):
 im=Image.new('RGB',(1080,1350),'black'); d=ImageDraw.Draw(im)
 if border: d.rectangle((30,30,1050,1320),outline=border,width=3)
 head=ImageFont.truetype(FONT,88); x=100
 for size in range(48,23,-2):
  body=ImageFont.truetype(FONT,size); lines=[]; line=''
  for word in ('“'+verse+'”').split():
   trial=(line+' '+word).strip()
   if d.textlength(trial,font=body)>880 and line: lines.append(line);line=word
   else: line=trial
  lines.append(line); step=int(size*1.35); height=110+len(lines)*step
  if height<=720: break
 y=(1350-height)//2; d.text((x,y),ref.upper(),font=head,fill='#F4F2ED'); y+=110
 for line in lines: d.text((x,y),line,font=body,fill='#F4F2ED');y+=step
 d.text((540,1190),CFG['brand'],font=ImageFont.truetype(FONT,22),fill='#454545',anchor='mm');im.save(path,quality=95)
def main():
 p=argparse.ArgumentParser();p.add_argument('--date',default=date.today().isoformat());p.add_argument('--count',type=int,default=3);p.add_argument('--record',action='store_true');p.add_argument('--occasion',choices=['none',*CFG['colors']]);a=p.parse_args(); day=date.fromisoformat(a.date); special=occasion(day) if a.occasion is None else a.occasion
 history_path=ROOT/'history.json'; history=json.loads(history_path.read_text()) if history_path.exists() else []
 used={h['reference'] for h in history if (day-date.fromisoformat(h['date'])).days<CFG['cooldown_days']}; pool=[v for v in json.loads((ROOT/'verses.json').read_text()) if v[0] not in used]; rng=random.Random(day.isoformat()+str(len(history)));rng.shuffle(pool);pool.sort(key=lambda v:v[2]!=special)
 if len(pool)<a.count: raise SystemExit('Not enough unused verses. Expand verses.json; cooldown will not be bypassed.')
 out=ROOT/'output';out.mkdir(exist_ok=True); posts=[]
 for i,(ref,verse,theme) in enumerate(pool[:a.count],1):
  path=out/f'post_{i}.jpg';render(ref,verse,path,CFG['colors'].get(special) if CFG['decorations']=='special_only' else None);posts.append({'reference':ref,'date':day.isoformat(),'theme':theme,'file':path.name,'caption':f'{ref} | Douay-Rheims\n\n{verse}\n\n#DailyDoseDevotion #Catholic #Scripture #DailyBibleVerse'})
 (out/'posts.json').write_text(json.dumps(posts,indent=2));
 if a.record: history_path.write_text(json.dumps(history+posts,indent=2)+'\n')
if __name__=='__main__': main()
