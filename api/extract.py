from http.server import BaseHTTPRequestHandler
import json, urllib.parse
import yt_dlp
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q=urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        url=(q.get('url') or [''])[0]
        try:
            opts={'quiet':True,'no_warnings':True,'noplaylist':True,'format':'bv*[height<=720]+ba/b[height<=720]/b','extractor_args':{'youtube':{'player_client':['tv','web_safari','android_vr','ios']}}}
            with yt_dlp.YoutubeDL(opts) as y:
                info=y.extract_info(url,download=False)
            fmts=info.get('requested_formats') or []
            direct=info.get('url') or (fmts[0].get('url') if fmts else '')
            out={'title':info.get('title') or 'Video','thumbnail':info.get('thumbnail') or '','duration':info.get('duration') or 0,'directUrl':direct,'audioUrl':(fmts[1].get('url') if len(fmts)>1 else '')}
            code=200
        except Exception as e:
            out={'error':str(e)[:300]}; code=422
        body=json.dumps(out).encode()
        self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
