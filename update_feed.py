#!/usr/bin/env python3
"""Fetch and validate public Diavgeia RSS, retaining last known good feed."""
import datetime as dt
import os
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET

URL = 'https://et.diavgeia.gov.gr/f/50202/rss'
OUT = Path('rss.xml')
STATUS = Path('status.txt')
req = urllib.request.Request(URL, headers={'User-Agent': 'DiavgeiaPublicRSSMirror/1.0', 'Accept': 'application/rss+xml, application/xml, text/xml'})
try:
    with urllib.request.urlopen(req, timeout=35) as response:
        if response.status != 200:
            raise ValueError(f'HTTP {response.status}')
        data = response.read(3_000_001)
    if len(data) > 3_000_000:
        raise ValueError('RSS exceeds size limit')
    root = ET.fromstring(data)
    if root.tag != 'rss' or root.attrib.get('version') != '2.0':
        raise ValueError('Not RSS 2.0')
    channel = root.find('channel')
    if channel is None:
        raise ValueError('Missing channel')
    items = channel.findall('item')
    if not items:
        raise ValueError('No items; preserve last good feed')
    for item in items:
        link = (item.findtext('link') or '').strip()
        if not link.startswith('https://diavgeia.gov.gr/decision/view/'):
            raise ValueError('Unexpected decision link')
    for item in items[7:]:
        channel.remove(item)
    # Build valid UTF-8 RSS without adding external content.
    tmp = OUT.with_suffix('.tmp')
    ET.ElementTree(root).write(tmp, encoding='utf-8', xml_declaration=True)
    ET.parse(tmp)
    os.replace(tmp, OUT)
    STATUS.write_text('Last successful update (UTC): ' + dt.datetime.now(dt.timezone.utc).isoformat() + '\n', encoding='utf-8')
    print(f'Updated {OUT} with {min(len(items), 7)} items')
except Exception as exc:
    print(f'Fetch failed: {type(exc).__name__}: {exc}; retaining previous feed')
    if not OUT.exists():
        raise SystemExit('No previously validated RSS is available yet')
