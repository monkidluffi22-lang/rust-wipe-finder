import json
import time
from datetime import datetime, timezone
from urllib.request import Request, urlopen

BASE = "https://rustly.com/api/v1/servers/"
all_servers = []
page = 1
while page <= 30:
    url = f"{BASE}?page={page}&perPage=50"
    req = Request(url, headers={"User-Agent": "Rust-Wipe-Finder/1.0", "Accept": "application/json"})
    with urlopen(req, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if isinstance(payload, list):
        batch = payload
        total_pages = None
    else:
        batch = payload.get("servers") or payload.get("data") or payload.get("results") or []
        meta = payload.get("meta") or {}
        total_pages = payload.get("totalPages") or payload.get("lastPage") or meta.get("last_page")
    if not isinstance(batch, list):
        raise RuntimeError("Unexpected Rustly API response")
    all_servers.extend(batch)
    if total_pages:
        if page >= int(total_pages):
            break
    elif len(batch) < 50:
        break
    page += 1
    time.sleep(0.15)

if not all_servers:
    raise RuntimeError("Rustly returned zero servers; refusing to overwrite the last good snapshot")
with open("data/servers.json", "w", encoding="utf-8") as file:
    json.dump({
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "source": BASE,
        "servers": all_servers
    }, file, ensure_ascii=False, separators=(",", ":"))
print(f"Saved {len(all_servers)} servers")
