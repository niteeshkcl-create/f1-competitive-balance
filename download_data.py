"""Cache Jolpica results and calendars, then write a checksum manifest.

Run from any directory with Python 3. Cached files are reused. To refresh the
snapshot, move data/raw aside first and rerun. Analysis uses cached data only.
"""
import hashlib
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'data/raw'
RAW.mkdir(parents=True, exist_ok=True)


def get_cached(path, url):
    if path.exists():
        return json.loads(path.read_text())
    for attempt in range(10):
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                payload = response.read()
            data = json.loads(payload)
            path.write_bytes(payload)
            time.sleep(1.5)
            return data
        except urllib.error.HTTPError as error:
            if attempt == 9 or error.code not in [429, 500, 502, 503, 504]:
                raise
            pause = max(float(error.headers.get('Retry-After', 0)), 10 * (attempt + 1))
            print('Server requested a pause:', pause, 'seconds', flush=True)
            time.sleep(pause)
        except (urllib.error.URLError, TimeoutError):
            if attempt == 9:
                raise
            time.sleep(10 * (attempt + 1))
    raise RuntimeError('Unreachable retry state')


def describe(path, url, kind, total):
    return {
        'file': str(path.relative_to(ROOT)), 'url': url, 'kind': kind,
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'retrieved_utc': datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(),
        'total': total,
    }


if __name__ == '__main__':
    manifest = []
    for year in range(2000, 2026):
        offset = 0
        while True:
            path = RAW / f'{year}_{offset}.json'
            url = f'https://api.jolpi.ca/ergast/f1/{year}/results.json?limit=100&offset={offset}'
            metadata = get_cached(path, url)['MRData']
            manifest.append(describe(path, url, 'results', int(metadata['total'])))
            offset += int(metadata['limit'])
            if offset >= int(metadata['total']):
                break
        path = RAW / f'{year}_calendar.json'
        url = f'https://api.jolpi.ca/ergast/f1/{year}.json?limit=100'
        metadata = get_cached(path, url)['MRData']
        assert len(metadata['RaceTable']['Races']) == int(metadata['total'])
        manifest.append(describe(path, url, 'calendar', int(metadata['total'])))
        print(year, 'complete', flush=True)
    (ROOT / 'data/manifest.json').write_text(json.dumps(manifest, indent=2))
