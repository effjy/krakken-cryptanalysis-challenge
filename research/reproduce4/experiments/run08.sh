set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
factor --version | head -1
gcc -O3 -shared -fPIC -pthread experiments/model04.c krakken.c -o experiments/check08.so
for name in rank linear orders dom sparse witness single upper; do
 python3 -u "experiments/${name}08.py" > "evidence/${name}08.txt"
done
sha256sum -c SOURCE_MANIFEST.sha256
