"""Chrome real com perfil descartável e duas abas locais, sem emulação de foco."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
import json
import os
import subprocess
import time

script = b"""
<script type="module">
const wait = ms => new Promise(resolve => setTimeout(resolve,ms))
const events = []
const state = () => document.querySelector('#estado').textContent
const click = id => document.getElementById(id).click()
document.addEventListener('visibilitychange', () => {
  queueMicrotask(() => events.push([document.visibilityState,state()]))
})
window.addEventListener('load', async () => {
  click('iniciar')
  while (document.getElementById('onda').disabled) await wait(100)
  for (const manual of [false,true]) {
    click('comida')
    if (manual) click('pausar')
    const other = window.open('/segunda','_blank')
    while (other && !other.closed) await wait(200)
    await wait(500)
  }
  await fetch('/resultado',{method:'POST',body:JSON.stringify(events)})
  window.close()
})
</script>
"""
done = Event()
events = []


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            body = Path('laboratorio.html').read_bytes().replace(b'</html>', script + b'</html>')
        elif self.path == '/segunda':
            body = b'<title>Teste de visibilidade</title><script>setTimeout(()=>window.close(),2500)</script>'
        else:
            return super().do_GET()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != '/resultado':
            return self.send_error(404)
        events.extend(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        self.send_response(204)
        self.end_headers()
        done.set()

    def log_message(self, *args):
        pass


chrome = Path(os.environ['ProgramFiles']) / 'Google/Chrome/Application/chrome.exe'
with TemporaryDirectory(ignore_cleanup_errors=True) as profile, ThreadingHTTPServer(('127.0.0.1',0), Handler) as server:
    proc = subprocess.Popen([chrome, '--user-data-dir=' + profile, '--no-first-run',
                             '--no-default-browser-check', '--disable-popup-blocking',
                             f'http://127.0.0.1:{server.server_port}/'])
    try:
        server.timeout = 0.25
        end = time.monotonic() + 35
        while not done.is_set() and time.monotonic() < end:
            server.handle_request()
        print(events)
        assert events == [['hidden','Suspenso'],['visible','Em execução'],
                          ['hidden','Pausado'],['visible','Pausado']]
    finally:
        proc.terminate()
        proc.wait(timeout=10)
