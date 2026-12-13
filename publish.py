"""Meta Graph publishing; dry run unless explicitly enabled. Instagram uses a public image URL."""
import argparse,json,os,time,urllib.request,urllib.parse
from pathlib import Path
ROOT=Path(__file__).parent

def call(path, token, fields=None, image=None):
    version=os.environ['META_GRAPH_VERSION']
    url=f'https://graph.facebook.com/{version}/{path}'
    data=dict(fields or {},access_token=token)
    if image:
        boundary='DevotionUploadBoundary'
        payload=b''.join(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k,v in data.items())
        payload+=f'--{boundary}\r\nContent-Disposition: form-data; name="source"; filename="post.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode()+image.read_bytes()+f'\r\n--{boundary}--\r\n'.encode()
        req=urllib.request.Request(url,payload,{'Content-Type':f'multipart/form-data; boundary={boundary}'})
    elif fields is None:
        req=urllib.request.Request(url+'?'+urllib.parse.urlencode(data))
    else: req=urllib.request.Request(url,urllib.parse.urlencode(data).encode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            error = json.loads(e.read()).get('error', {})
        except (ValueError, AttributeError):
            error = {}

        raise RuntimeError(
            f"Meta HTTP {e.code}; "
            f"type={error.get('type')}; "
            f"code={error.get('code')}; "
            f"subcode={error.get('error_subcode')}"
        ) from None

def main():
    p=argparse.ArgumentParser();p.add_argument('--live',action='store_true');p.add_argument('--slot',required=True);a=p.parse_args()
    post=json.loads((ROOT/'output/posts.json').read_text())[0]
    if not a.live: print('DRY RUN: no Meta requests');return
    targets=os.environ.get('META_TARGETS','facebook,instagram').split(',')
    ledger=ROOT/'published.json'; state=json.loads(ledger.read_text()) if ledger.exists() else {}
    key=post['date']+'-'+a.slot
    entry=state.setdefault(key,{'reference':post['reference']})
    if entry['reference']!=post['reference']: raise SystemExit('Slot already assigned to another verse; reconcile before retrying')
    def save(): ledger.write_text(json.dumps(state,indent=2)+'\n')
    for target in targets:
        if target in entry: continue
        if target=='facebook':
                        result = call(
                os.environ['FB_PAGE_ID'] + '/photos',
                os.environ['FB_PAGE_TOKEN'],
                {
                    'caption': post['caption'],
                    'url': os.environ['PUBLIC_IMAGE_URL']
                }
            )
        elif target=='instagram':
            token=os.environ['IG_ACCESS_TOKEN']; account=os.environ['IG_USER_ID']; url=os.environ['PUBLIC_IMAGE_URL']
            cid=call(account+'/media',token,{'image_url':url,'caption':post['caption']})['id']
            for _ in range(24):
                # Container status requires explicit fields on GET.
                version=os.environ['META_GRAPH_VERSION']; q=urllib.parse.urlencode({'fields':'status_code','access_token':token})
                try:
                    with urllib.request.urlopen(f'https://graph.facebook.com/{version}/{cid}?{q}',timeout=30) as r: status=json.load(r).get('status_code')
                except urllib.error.HTTPError as e: raise RuntimeError(f'Container status HTTP {e.code}') from None
                if status=='FINISHED': break
                if status in ('ERROR','EXPIRED'): raise RuntimeError('Instagram container '+status)
                time.sleep(5)
            else: raise RuntimeError('Instagram container not ready')
            result=call(account+'/media_publish',token,{'creation_id':cid})
        else: raise ValueError('Unknown target')
        entry[target]=result.get('post_id') or result['id'];save();print('Published',target,entry[target])
if __name__=='__main__': main()
