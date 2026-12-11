"""Import public-domain Douay-Rheims 1899 from eBible USFM."""
import json,re,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/"engDRA_usfm.zip"
CODES='GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH TOB JDT EST JOB PSA PRO ECC SNG WIS SIR ISA JER LAM BAR EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL 1MA 2MA MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
NAMES='Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Tobit|Judith|Esther|Job|Psalms|Proverbs|Ecclesiastes|Song of Songs|Wisdom|Sirach|Isaiah|Jeremiah|Lamentations|Baruch|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|1 Maccabees|2 Maccabees|Matthew|Mark|Luke|John|Acts|Romans|1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation'.split('|')
def parse(s):
 s=re.sub(r'\\(?:f|x)\s.*?\\(?:f|x)\*','',s,flags=re.S)
 s=re.sub(r'\\w\s+([^|\\]+)(?:\|[^\\]*)?\\w\*',r'\1',s)
 code=re.search(r'\\id\s+(\w+)',s).group(1); chapter=0; rows=[]; current=None
 for line in s.splitlines():
  m=re.match(r'\\c\s+(\d+)',line)
  if m: chapter=int(m[1]);current=None;continue
  m=re.match(r'\\v\s+(\d+(?:-\d+)?)\s*(.*)',line)
  if m: current=[chapter,m[1],m[2]];rows.append(current);continue
  if current and (not line.startswith('\\') or re.match(r'\\(?:p|q\d*|m|pi\d*)\s',line)): current[2]+=' '+re.sub(r'^\\\w+\s*','',line)
 for row in rows:
  row[2]=' '.join(re.sub(r'\\\+?\w+\*?\s?','',row[2]).split())
 return code,rows
def load():
 z=zipfile.ZipFile(SOURCE)
 books={}
 for n in z.namelist():
  if n.lower().endswith(('.usfm','.sfm')):
   code,rows=parse(z.read(n).decode('utf-8-sig'));books[code]=rows
 missing=set(CODES)-books.keys()
 if missing: raise ValueError(f'Missing canonical books: {missing}')
 data={f'{name} {c}:{v}':t for code,name in zip(CODES,NAMES) for c,v,t in books[code] if t}
 if len(data)!=35811: raise ValueError('Incomplete corpus')
 if any('strong=' in t or '\\' in t or '|' in t for t in data.values()): raise ValueError('Residual USFM markup')
 (ROOT/'bible.json').write_text(json.dumps(data,ensure_ascii=False));print(len(data),'verses; 73 books')
if __name__=='__main__':load()
