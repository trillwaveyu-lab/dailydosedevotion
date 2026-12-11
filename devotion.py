import argparse, json, random
from datetime import date, timedelta
from pathlib import Path
from selection import select, context_for
from liturgy import calendar
from reflections import reflection
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/'config.json').read_text())
FONT='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'
def render(ref,verse,path,border=None,context=None):
 im=Image.new('RGB',(1080,1350),'black'); d=ImageDraw.Draw(im)
 if border: d.rectangle((30,30,1050,1320),outline=border,width=3)
 x=100
 for hs in range(88,29,-2):
  head=ImageFont.truetype(FONT,hs)
  if d.textlength(ref.upper(),font=head)<=880: break
 for size in range(48,23,-2):
  body=ImageFont.truetype(FONT,size); lines=[]; line=''
  for word in ('“'+verse+'”').split():
   trial=(line+' '+word).strip()
   if d.textlength(trial,font=body)>880 and line: lines.append(line);line=word
   else: line=trial
  lines.append(line)
  if len(lines)>1 and len(lines[-1].split())==1:
   prev=lines[-2].split()
   if len(prev)>2:
    lines[-2]=' '.join(prev[:-1]); lines[-1]=prev[-1]+' '+lines[-1]
  step=int(size*1.35); height=110+len(lines)*step+(150 if context else 0)
  if height<=720: break
 y=(1350-height)//2; d.text((x,y),ref.upper(),font=head,fill='#F4F2ED'); y+=110
 for line in lines: d.text((x,y),line,font=body,fill='#F4F2ED');y+=step
 if context:
  y+=24; d.line((x,y,x+70,y),fill='#777777',width=2); y+=20
  d.text((x,y),'IN CONTEXT',font=ImageFont.truetype(FONT,25),fill='#AAAAAA'); y+=38
  cf=ImageFont.truetype(FONT.replace('Regular','Italic'),32); line=''
  for word in context.split():
   trial=(line+' '+word).strip()
   if d.textlength(trial,font=cf)>880 and line: d.text((x,y),line,font=cf,fill='#AAAAAA'); y+=43;line=word
   else: line=trial
  d.text((x,y),line,font=cf,fill='#AAAAAA')
 d.text((540,1190),CFG['brand'],font=ImageFont.truetype(FONT,22),fill='#626262',anchor='mm');im.save(path,quality=95)
def theme_hashtag(theme):
 return '#'+{'mary':'BlessedVirginMary','eucharist':'HolyEucharist','faith_works':'FaithAndWorks','prayer_dead':'PrayForTheDead','church':'CatholicChurch','confession':'SacramentOfReconciliation'}.get(theme,theme.replace('_',' ').title().replace(' ',''))
def main():
 p=argparse.ArgumentParser();p.add_argument('--date',default=date.today().isoformat());p.add_argument('--count',type=int,default=3);p.add_argument('--slot',type=int,choices=[1,2,3]);p.add_argument('--record',action='store_true');p.add_argument('--occasion',choices=['none',*CFG['colors']]);p.add_argument('--no-context',action='store_true');a=p.parse_args(); day=date.fromisoformat(a.date); lit=calendar(day); special=lit['theme'] if a.occasion is None else a.occasion; border=({'gold':'#887449','purple':'#59465e','red':'#783b3b'}.get(lit['color']) if a.occasion is None else CFG['colors'].get(a.occasion))
 history_path=ROOT/'history.json'; history=json.loads(history_path.read_text()) if history_path.exists() else []
 used={h['reference'] for h in history if 0 <= (day-date.fromisoformat(h['date'])).days<CFG['cooldown_days']}
 contexts=json.loads((ROOT/'contexts.json').read_text()); bible_path=ROOT/'bible.json'
 if not bible_path.exists(): raise SystemExit('Run python bible.py first; full corpus required.')
 bible=json.loads(bible_path.read_text()); curated=json.loads((ROOT/'verses.json').read_text())
 pool=select(bible,curated,contexts,used,a.count,day.isoformat()+str(len(history)),special,slot_offset=(a.slot-1 if a.slot else 0))
 out=ROOT/'output';out.mkdir(exist_ok=True); posts=[]
 for i,(ref,verse,theme) in enumerate(pool[:a.count],1):
  verse=bible.get(ref,verse); context,context_level=context_for(ref,contexts); path=out/f'post_{i}.jpg';render(ref,verse,path,border if CFG['decorations']=='special_only' else None,context if not a.no_context else None);posts.append({'reference':ref,'date':day.isoformat(),'theme':theme,'liturgical_season':lit['season'],'occasion':lit['occasion'],'context':context,'context_level':context_level,'file':path.name,'caption':f'{ref} | Douay-Rheims\n\n{reflection(ref,theme)}\n\n#DailyDoseDevotion #Catholic #Scripture #DailyBibleVerse {theme_hashtag(theme)}'})
 (out/'posts.json').write_text(json.dumps(posts,indent=2));
 if a.record: history_path.write_text(json.dumps(history+posts,indent=2)+'\n')
if __name__=='__main__': main()
