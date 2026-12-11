"""Select verified corpus text with conservative book-level context fallback."""
import re, random, json
from pathlib import Path
from bible import NAMES
GOSPELS={'Matthew','Mark','Luke','John'}
LETTERS=set(NAMES[NAMES.index('Romans'):NAMES.index('Revelation')])
def book(ref): return ref.rsplit(' ',1)[0]
def context_for(ref, notes):
 if ref in notes: return notes[ref], 'passage'
 b=book(ref); chapter=ref.rsplit(' ',1)[1].split(':')[0]
 if b in GOSPELS: text=f'From the Gospel according to {b}, chapter {chapter}.'
 elif b in LETTERS: text=f'From the New Testament letter of {b}, chapter {chapter}.'
 elif b=='Psalms': text=f'From Psalm {chapter}, in the biblical collection of prayers and songs.'
 else: text=f'From the Book of {b}, chapter {chapter}.'
 return text,'book'
def select(corpus, curated, notes, used, count, seed, season=None,slot_offset=0):
 rng=random.Random(seed); tags={r:t for r,v,t in curated}; tags.update(json.loads(Path(__file__).with_name('themes.json').read_text())); candidates=[]
 for ref, verse in corpus.items():
  if ref in used or not 35<=len(verse)<=300 or not re.search(r'[.!?][”\"]?$',verse): continue
  if book(ref) not in NAMES: continue
  candidates.append((ref,verse,tags.get(ref,'scripture')))
 rng.shuffle(candidates)
 chosen=[]; books=set(); themes=set()
 for slot in range(slot_offset,slot_offset+count):
  available=[v for v in candidates if v not in chosen and book(v[0]) not in books]
  if not available: available=[v for v in candidates if v not in chosen]
  if not available: raise ValueError('Not enough unused passages')
  def score(v):
   r,_,t=v; return (int(slot==0 and season is not None and t==season), int(slot==1 and t in {'eucharist','mary','church','confession','faith_works','tradition','baptism','anointing','marriage','saints','prayer_dead'}), int(r in notes and slot<2), int(t not in themes), int(r in notes))
  v=max(available,key=score);chosen.append(v);books.add(book(v[0]));themes.add(v[2])
 return chosen
