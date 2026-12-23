"""Repository checks; no network access or live telemetry collection.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]

def main():
    failures = []
    for path in ROOT.rglob('*'):
        if not path.is_file() or '.git' in path.parts or '__pycache__' in path.parts or path == Path(__file__):
            continue
        text = path.read_text(errors='ignore')
        if re.search(r'(?i)https?://(?!127\.0\.0\.1|localhost|github\.com)', text):
            failures.append(f'external URL: {path}')
        if any(x in text for x in ('BEGIN RSA PRIVATE KEY', 'ghp_', 'AWS_SECRET_ACCESS_KEY')):
            failures.append(f'credential marker: {path}')
        if 'socket.' in text or 'requests.' in text:
            failures.append(f'network client marker: {path}')
    if failures:
        raise SystemExit('\n'.join(failures))
    print('monitoring safety checks passed: synthetic events, no secrets, no network clients')

if __name__ == '__main__':
    main()
