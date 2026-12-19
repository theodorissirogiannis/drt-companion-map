# MIT License. Copyright (c) 2025-2026 theodorissirogiannis. See LICENSE.
"""Checks a DRT Companion Map jar against pack/ (this repo's files).

    python3 verify.py JAR

The jar matches when it has exactly the entries of pack/ (no more, no fewer), every entry has the same bytes, and nothing
in it is code (.class) or another jar. Compressed bytes can differ between zlib builds, so the check is by contents; the
verdict also says whether the jar is byte-identical to a fresh build. Exit 0 on a match, 1 on a mismatch, 2 on usage. Stdlib only.
"""
import os
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402


def compare(jar, pack=build.PACK):
    """Returns (problems, entry count) for the jar against the pack folder."""
    problems = []
    expected = build.read_pack(pack)
    with zipfile.ZipFile(jar) as z:
        names = [i.filename for i in z.infolist() if not i.is_dir()]
        if len(names) != len(set(names)):
            problems.append('duplicate entries in the jar')
        for n in sorted(set(names)):
            if n.endswith(('.class', '.jar')):
                problems.append('%s: code or a nested jar' % n)
            elif n not in expected:
                problems.append('%s: not in pack/' % n)
        for n in sorted(expected):
            if n not in names:
                problems.append('%s: missing from the jar' % n)
            elif z.read(n) != expected[n]:
                problems.append('%s: differs from pack/' % n)
    return problems, len(expected)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__)
        return 2
    jar = argv[0]
    problems, count = compare(jar)
    if problems:
        print('MISMATCH: %d problem(s)' % len(problems))
        for p in problems[:50]:
            print('  ' + p)
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        rebuilt = os.path.join(tmp, 'rebuilt.jar')
        build.write_zip(rebuilt, build.read_pack())
        same = build.sha256(rebuilt) == build.sha256(jar)
        print('MATCH: %d entries, every one identical to pack/, no code' % count)
        print('jar      SHA-256 %s' % build.sha256(jar))
        print('rebuild  SHA-256 %s' % build.sha256(rebuilt))
        print('byte-identical to a fresh build: %s' % ('yes' if same else 'no (contents are identical; compression differs)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
