# MIT License. Copyright (c) 2025-2026 theodorissirogiannis. See LICENSE.
"""Builds the DRT Companion Map jar from pack/ (this repo's files).

    python3 build.py [OUT_DIR]

Writes OUT_DIR/drt-companion-map-<version>.jar (default: the current folder); <version> is read from pack/fabric.mod.json.
Prints the jar's SHA-256. The entries are sorted by name, each has a fixed time and mode, PNG files are stored and the
rest deflated, so the same pack gives the same entries every time (the compressed bytes can differ between zlib builds;
verify.py compares the contents). Stdlib only.
"""
import hashlib
import json
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.join(HERE, 'pack')
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def read_pack(pack=PACK):
    """{entry name: bytes} of every file under pack/, names with '/' separators."""
    entries = {}
    for dirpath, _dirs, files in os.walk(pack):
        for f in files:
            path = os.path.join(dirpath, f)
            with open(path, 'rb') as fh:
                entries[os.path.relpath(path, pack).replace(os.sep, '/')] = fh.read()
    return entries


def write_zip(out, entries):
    """The one writer of the map jar: sorted entries, fixed time, PNG stored, everything else deflated, mode 0644."""
    tmp = out + '.part'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for name in sorted(entries):
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_STORED if name.endswith('.png') else zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, entries[name])
    os.replace(tmp, out)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) > 1:
        print(__doc__)
        return 2
    entries = read_pack()
    if 'fabric.mod.json' not in entries:
        print('pack/fabric.mod.json is missing')
        return 1
    version = json.loads(entries['fabric.mod.json'])['version']
    out_dir = argv[0] if argv else '.'
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, 'drt-companion-map-%s.jar' % version)
    write_zip(out, entries)
    print('%s  %s' % (sha256(out), out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
