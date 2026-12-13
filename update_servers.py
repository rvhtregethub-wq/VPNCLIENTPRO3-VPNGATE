import csv, io, json, urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = 'https://www.vpngate.net/api/iphone/'
req = urllib.request.Request(URL, headers={'User-Agent': 'VPNCLIENTPRO3-VPNGATE/1.0'})
with urllib.request.urlopen(req, timeout=40) as response:
    raw = response.read().decode('utf-8-sig', errors='replace')

lines = [line for line in raw.splitlines() if line.strip() and not line.startswith('*')]
if not lines:
    raise SystemExit('VPN Gate returned an empty response')
header = lines[0].lstrip('#')
reader = csv.DictReader(io.StringIO('\n'.join([header] + lines[1:])))
servers = []
for row in reader:
    if not row.get('HostName') or not row.get('IP'):
        continue
    servers.append(row)
if not servers:
    raise SystemExit('No valid VPN Gate servers parsed; refusing to overwrite servers.json')

payload = {
    'source': URL,
    'updated_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
    'count': len(servers),
    'servers': servers,
}
Path('servers.json').write_text(json.dumps(payload, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(f'Saved {len(servers)} servers to servers.json')
