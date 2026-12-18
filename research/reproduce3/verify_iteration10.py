"""Replay the nine retained scalar verifiers and check their recorded evidence."""
import ctypes as ct
import hashlib
from pathlib import Path
import subprocess
import sys
import time
import tempfile


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if not __debug__ or sys.byteorder != 'little':
        raise RuntimeError('use unoptimized Python on a little-endian host')
    expected = {
        'krakken.c': '4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6',
        'krakken.h': '83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c',
    }
    files = [Path('iteration4_basis.txt')] + list(Path('.').glob('iteration*_evidence.txt'))
    before = {p: fingerprint(p) for p in files}
    for name, digest in expected.items():
        assert fingerprint(Path(name)) == digest
    with tempfile.TemporaryDirectory() as tmp:
        lib = Path(tmp) / 'scalar.so'
        subprocess.run(['cc','-O2','-shared','-fPIC','-pthread','krakken.c','-o',str(lib)], check=True)
        c = ct.CDLL(str(lib))
        c.rc_get.argtypes = [ct.c_int]
        c.rc_get.restype = ct.POINTER(ct.c_uint64)
        c.init_rc_vectors()
        raw = hashlib.shake_128(b'Krakken-2048 Abyssal v1 - Primary ').digest(2048)
        for j in range(256):
            word = int.from_bytes(raw[8*j:8*j+8],'little')
            assert word and word == c.rc_get(j//32)[j%32]
        print('all 256 indexed round constants matched SHAKE128')
    for i in range(1,10):
        start = time.monotonic()
        name = 'verify.py' if i==1 else f'verify_iteration{i}.py'
        output = subprocess.check_output([sys.executable,'-E','-B',name],text=True)
        if i==5:
            lines = Path('iteration5_evidence.txt').read_text().splitlines()
            assert len(lines)==10 and all(line in output.splitlines() for line in lines)
        elif i in (6,7,8):
            assert output == Path(f'iteration{i}_evidence.txt').read_text()
        elif i==9:
            assert output.strip()=='public comparisons 3840 total derived public and model permutation calls 10560'
        print(f'{name} passed in {time.monotonic()-start:.2f}s',flush=True)
    assert all(fingerprint(p)==v for p,v in before.items())
    assert all(fingerprint(Path(n))==v for n,v in expected.items())


if __name__=='__main__':
    main()
