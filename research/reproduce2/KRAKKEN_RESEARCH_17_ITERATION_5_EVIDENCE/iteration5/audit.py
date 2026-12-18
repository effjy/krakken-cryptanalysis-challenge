from pathlib import Path
b=Path('boom.bin').read_bytes();c=Path('clang_check/boom.bin').read_bytes();assert all(b[r*2304*257:r*2304*257+32*257]==c[r*32*257:(r+1)*32*257] for r in range(8))
assert Path('rot_counts.bin').read_bytes()[:32*8]==Path('clang_check/rot_counts.bin').read_bytes()
for f in ['masks.bin','rot_support.bin']:assert Path(f).read_bytes()==Path('clang_check',f).read_bytes()
print('Clang: 256 boomerang rows and 256 rotational counts match GCC; masks/support match')
