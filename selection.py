"""Select verified corpus text with conservative book-level context fallback."""
import re, random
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
def select(corpus, curated, notes, used, count, seed, season=None):
 rng=random.Random(seed); tags={r:t for r,v,t in curated}; candidates=[]
 for ref, verse in corpus.items():
  if ref in used or not 35<=len(verse)<=300 or not re.search(r'[.!?][”\"]?$',verse): continue
  if book(ref) not in NAMES: continue
  candidates.append((ref,verse,tags.get(ref,'scripture')))
 rng.shuffle(candidates)
 chosen=[]; books=set(); themes=set()
 for slot in range(count):
  available=[v for v in candidates if v not in chosen and book(v[0]) not in books]
  if not available: available=[v for v in candidates if v not in chosen]
  if not available: raise ValueError('Not enough unused passages')
  def score(v):
   r,_,t=v; return (int(slot==0 and season is not None and t==season),int(slot==1 and r in notes and t not in themes),int(t not in themes),int(slot==2 and book(r) not in GOSPELS))
  v=max(available,key=score);chosen.append(v);books.add(book(v[0]));themes.add(v[2])
 return chosen
