"""Fetch official scripts as data. Only the offline probe executes them."""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.request as http
import uuid
from zipfile import ZipFile

SCRIPTS = ('scripts/quark-drive.cjs', 'scripts/hash-worker.cjs')
LIMIT = 16 << 20


class QuarkOnly(http.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, url):
        if not re.match(r'https://pdds(?:-[a-z0-9-]+)?\.quark\.cn/', url):
            raise ValueError('Unexpected redirect')
        return super().redirect_request(req, fp, code, msg, headers, url)


def get(url):
    for attempt in range(3):
        try:
            with http.build_opener(QuarkOnly).open(url, timeout=20) as response:
                data = response.read(LIMIT + 1)
                if len(data) > LIMIT:
                    raise ValueError('Oversized response')
                return data
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2)


def number(v):
    if not re.fullmatch(r'(?:0|[1-9]\d{0,4})(?:\.(?:0|[1-9]\d{0,4})){2}', v, re.ASCII):
        raise ValueError('Invalid version')
    return tuple(map(int, v.split('.')))


def candidate():
    url = 'https://open-api-drive.quark.cn/agent/v1/skill_config?req_id=' + uuid.uuid4().hex
    info = json.loads(get(url))['data']['config']
    version, url = info['qkPanVersion'], info['qkPan']
    number(version)
    if not url.startswith('https://pdds.quark.cn/'):
        raise ValueError('Unexpected download origin')
    with ZipFile(io.BytesIO(get(url))) as archive:
        files = {}
        for name in SCRIPTS:
            if archive.namelist().count(name) != 1 or not 0 < archive.getinfo(name).file_size <= LIMIT:
                raise ValueError('Invalid archive')
            files[name] = archive.read(name)
    return version, files


def validate(catalog, version, pins, *reports):
    if any(report != [version, *pins] for report in reports):
        raise ValueError('Runner or upstream mismatch')
    if version in catalog:
        if catalog[version] != pins:
            raise ValueError('Published version changed')
        return False
    if catalog and number(version) <= max(map(number, catalog)):
        raise ValueError('Downgrade')
    return True


def main(mode):
    path = Path('quark-builds.json')
    catalog = json.loads(path.read_text())
    version, files = candidate()
    pins = [hashlib.sha256(data).hexdigest() for data in files.values()]
    record = json.dumps([version, *pins])
    print(record)
    if mode == 'publish':
        reports = [json.loads(os.environ[k]) for k in ('EXPECTED','AMD','ARM')]
        if validate(catalog, version, pins, *reports):
            catalog[version] = pins
            path.write_text(json.dumps(catalog, indent=2) + '\n')
        return
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
        if mode == 'check':
            new = validate(catalog, version, pins)
            print('new=' + str(new).lower(), file=output)
        elif mode == 'prepare':
            validate(catalog, version, pins, json.loads(os.environ['EXPECTED']))
            folder = Path(os.environ['LAB'])/'qmt-runtime/quark/releases'/version
            (folder/'scripts').mkdir(parents=True)
            for name, data in files.items():
                (folder/name).write_bytes(data)
            (folder/'.verified').write_text(' '.join(pins))
            print('version=' + version, file=output)
        else:
            raise ValueError('Unknown step')
        print('record=' + record, file=output)


if __name__ == '__main__':
    main(sys.argv[1])
