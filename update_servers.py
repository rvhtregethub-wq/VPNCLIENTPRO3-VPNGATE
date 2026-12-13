
import csv
import io
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = "https://www.vpngate.net/api/iphone/"

req = urllib.request.Request(
    URL,
    headers={"User-Agent": "Mozilla/5.0 VPNCLIENTPRO3"}
)

with urllib.request.urlopen(req, timeout=60) as response:
    raw = response.read().decode("utf-8-sig", errors="replace")

lines = [
    line for line in raw.splitlines()
    if line.strip() and not line.startswith("*")
]

if not lines:
    raise RuntimeError("VPN Gate returned an empty response")

header = lines[0].lstrip("#")
reader = csv.DictReader(io.StringIO("\n".join([header] + lines[1:])))

servers = []

for row in reader:
    if row.get("HostName") and row.get("IP"):
        servers.append(row)

if not servers:
    raise RuntimeError("No valid servers found")

payload = {
    "source": URL,
    "updated_at": datetime.now(timezone.utc).isoformat(),
    "count": len(servers),
    "servers": servers
}

Path("servers.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print(f"SUCCESS: Saved {len(servers)} servers to servers.json")
