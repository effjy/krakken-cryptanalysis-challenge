set -eu
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version |head -1
python3 -V
gcc -O2 -fPIC -shared -pthread -fsanitize=undefined -fno-sanitize-recover=all experiments/model04.c experiments/inverse10.c krakken.c -o experiments/check11.so
for x in degree assurance decoder extend;do time python3 -Bu experiments/${x}11.py >evidence/${x}11.txt;done
sha256sum -c SOURCE_MANIFEST.sha256
