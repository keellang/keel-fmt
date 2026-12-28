import tempfile
import argparse
import pathlib
import subprocess
import sys

def run(fmt, args, data=None):
    return subprocess.run([str(fmt), *args], input=data, capture_output=True, timeout=60)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--fmt', required=True)
    ap.add_argument('--corpus', required=True)
    ns=ap.parse_args(); fmt=pathlib.Path(ns.fmt)
    assert run(fmt,['--version']).stdout == b'keel-fmt 1.0.0\n'
    assert run(fmt,['--help']).returncode == 0
    sample=b'package demo\nmodule main\n// keep this\npub fn add(a: Int,b: Int)->Int / {} = a+b\n'
    first=run(fmt,['--stdin'],sample); assert first.returncode == 0, first.stderr
    second=run(fmt,['--stdin'],first.stdout); assert second.returncode == 0 and second.stdout == first.stdout
    assert run(fmt,['--stdin','--check'],first.stdout).returncode == 0
    changed=run(fmt,['--stdin','--check'],sample); assert changed.returncode == 1 and changed.stdout == b''
    diff=run(fmt,['--stdin','--diff'],sample); assert diff.returncode == 1 and diff.stdout
    root=pathlib.Path(ns.corpus)
    for source in sorted(root.glob('*.keel')):
        data=source.read_bytes(); r=run(fmt,['--stdin'],data)
        assert r.returncode == 0, f'{source}: {r.stderr.decode()}'
        r2=run(fmt,['--stdin'],r.stdout)
        assert r2.returncode == 0 and r2.stdout == r.stdout, source
        for comment in (b'//', b'/*'):
            if comment in data:
                assert comment in r.stdout, f'{source}: comment lost'
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'sample.keel'; p.write_bytes(sample)
        r=run(fmt,[str(p)]); assert r.returncode == 0
        formatted=p.read_bytes(); assert formatted == first.stdout
        assert run(fmt,['--check',str(p)]).returncode == 0
    print('test_fmt.py: ok')

if __name__ == '__main__':
    try: main()
    except AssertionError as e:
        print(f'test_fmt.py: failed: {e}', file=sys.stderr); raise