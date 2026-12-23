# 로컬 배포 연습. 이 파일은 site와 같은 상위 폴더에 둡니다.
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import sys, tempfile, shutil
base=Path(__file__).resolve().parent
releases=base/'releases'
args=sys.argv[1:]
if args==['build']:
    files=['index.html','rule.js','docs.js']
    if not all((base/'site'/x).is_file() for x in files):
        sys.exit('site 폴더의 파일 세 개를 확인하세요.')
    releases.mkdir(exist_ok=True)
    dst=Path(tempfile.mkdtemp(prefix='v_',dir=releases))
    for name in files: shutil.copyfile(base/'site'/name,dst/name)
    print('버전 생성',dst.name)
elif len(args)==2 and args[0]=='serve':
    name=args[1]
    dest=releases/name
    if not name.startswith('v_') or not dest.is_dir() or dest.resolve().parent!=releases.resolve():
        sys.exit('생성된 버전 폴더 이름을 확인하세요.')
    class Handler(SimpleHTTPRequestHandler):
        def end_headers(self):
            self.send_header('Cache-Control','no-store')
            super().end_headers()
    try:
        with ThreadingHTTPServer(('127.0.0.1',8765),partial(Handler,directory=str(dest))) as server:
            print('http://127.0.0.1:8765/  종료 Ctrl+C',flush=True)
            server.serve_forever()
    except KeyboardInterrupt: pass
    except OSError: sys.exit('8765 포트 사용 중. 이전 실습 창에서 Ctrl+C로 종료하세요.')
else: print('python release.py build 또는 python release.py serve 버전이름')
