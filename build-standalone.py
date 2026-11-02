#!/usr/bin/env python3
"""Build the self-contained, offline brand book from the Pure HTML source.

    python3 build-standalone.py

Reads  "Kreators Clan Brand Guidelines (Pure HTML).html"  (edit this one)
Writes "Kreators Clan Brand Guidelines.html"              (share this one)

Every file under assets/ is embedded once. Images and download links are
swapped in by a small script at load time, so an image used ten times is
still stored only once; CSS url() references are inlined directly.
"""
import base64
import json
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "Kreators Clan Brand Guidelines (Pure HTML).html"
OUT = ROOT / "Kreators Clan Brand Guidelines.html"

ATTR = re.compile(r'\b(src|href)="(assets/[^"]+)"')
CSS_URL = re.compile(r"url\('(assets/[^']+)'\)")

LOADER = """<script>
(function(){
  var data=JSON.parse(document.getElementById('kc-assets').textContent), urls={};
  function url(p){
    if(!urls[p]){
      var d=data[p], bin=atob(d.b64), a=new Uint8Array(bin.length);
      for(var i=0;i<bin.length;i++)a[i]=bin.charCodeAt(i);
      urls[p]=URL.createObjectURL(new Blob([a],{type:d.mime}));
    }
    return urls[p];
  }
  document.querySelectorAll('[data-kc-src]').forEach(function(el){el.src=url(el.getAttribute('data-kc-src'));});
  document.querySelectorAll('[data-kc-href]').forEach(function(el){
    var p=el.getAttribute('data-kc-href');
    el.href=url(p);
    if(el.hasAttribute('download'))el.setAttribute('download',p.split('/').pop());
  });
})();
</script>
"""


def mime(path):
    return mimetypes.guess_type(path)[0] or "application/octet-stream"


def main():
    html = SRC.read_text(encoding="utf-8")

    def css_url(m):
        p = m.group(1)
        b64 = base64.b64encode((ROOT / p).read_bytes()).decode()
        return f"url('data:{mime(p)};base64,{b64}')"

    html = CSS_URL.sub(css_url, html)

    used = sorted(set(p for _, p in ATTR.findall(html)))
    html = ATTR.sub(lambda m: f'data-kc-{m.group(1)}="{m.group(2)}"', html)

    assets = {
        p: {"mime": mime(p), "b64": base64.b64encode((ROOT / p).read_bytes()).decode()}
        for p in used
    }
    blob = json.dumps(assets).replace("</", "<\\/")
    payload = f'<script type="application/json" id="kc-assets">{blob}</script>\n' + LOADER

    i = html.rindex("</body>")
    html = html[:i] + payload + html[i:]
    OUT.write_text(html, encoding="utf-8")
    print(f"{OUT.name}: {len(used)} assets embedded, {OUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
