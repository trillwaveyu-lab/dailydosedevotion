"""Select the oldest unfinished slot due today in Central Time."""
import json, os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

def choose(now, ledger, targets):
    day=now.date().isoformat()
    for slot,hour in enumerate((7,12,19),1):
        if now.hour >= hour and not all(t in ledger.get(f'{day}-{slot}',{}) for t in targets):
            return str(slot)
    return 'skip'

def main():
    now=datetime.now(ZoneInfo('America/Chicago'))
    path=Path('published.json')
    ledger=json.loads(path.read_text()) if path.exists() else {}
    targets=[t.strip() for t in os.environ.get('META_TARGETS','facebook,instagram').split(',') if t.strip()]
    if not targets or set(targets)-{'facebook','instagram'}: raise ValueError('Invalid META_TARGETS')
    manual=os.environ.get('GITHUB_EVENT_NAME')=='workflow_dispatch'
    slot=os.environ['MANUAL_SLOT'] if manual else choose(now,ledger,targets) if os.environ.get('ENABLED')=='true' else 'skip'
    print(f'Central time: {now.isoformat()}; targets: {targets}; selected slot: {slot}')
    with open(os.environ['GITHUB_OUTPUT'],'a') as f: f.write(f'slot={slot}\nday={now.date().isoformat()}\n')
if __name__=='__main__': main()
