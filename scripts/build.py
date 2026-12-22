"""Build the static site, rejecting missing or non-local dependencies."""
from pathlib import Path
from html.parser import HTMLParser
import re,shutil
from urllib.parse import urlsplit
root=Path(__file__).resolve().parents[1]; src=root/'src'; out=root/'out'
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for k in ('src','href','srcset'):
   if k not in a: continue
   for ref in ([s.strip().split()[0] for s in a[k].split(',')] if k=='srcset' else [a[k]]):
    u=urlsplit(ref)
    if u.scheme in ('mailto','tel') or not u.path:continue
    if tag=='a' and k=='href' and ref in ('https://www.zeffy.com/en-US/ticketing/hearts-of-hope-walk-2027-team-love-vs-team-hope', 'https://www.zeffy.com/en-US/peer-to-peer/color-my-chatterbox', 'https://www.healthychildren.org/English/ages-stages/baby/sleep/Pages/Preventing-SIDS.aspx', 'https://nationalshare.org/', 'https://nationalshare.org/online-support', 'https://firstcandle.org/bereavement-support-2/'):continue
    assert not u.scheme and not u.netloc,ref
    f=(src/u.path.lstrip('/')).resolve(); assert f.is_relative_to(src) and f.is_file(),ref
for f in src.glob('*.html'): Check().feed(f.read_text())
for f in src.rglob('*.css'):
 for ref in re.findall(r'url\(([^)]+)\)', f.read_text()): assert (f.parent/ref.strip(chr(34)+chr(39))).is_file(),ref
if out.exists():shutil.rmtree(out)
shutil.copytree(src,out);print('Built',len(list(out.rglob('*.html'))),'pages in',out)
