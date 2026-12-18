set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash experiments/06.sh > "$d/caps"
cmp "$d/caps" evidence/06-caps.txt
echo "06-caps identical"
python3 experiments/06-sum.py "$d/caps" > "$d/sum"
cmp "$d/sum" evidence/06-sum.txt
echo "06-sum identical"
for item in local control four grid; do
 if [ "$item" = local ]; then python3 experiments/06-local.py > "$d/test"
 else bash experiments/06-$item.sh > "$d/test"; fi
 cmp "$d/test" evidence/06-$item.txt
 echo "06-$item identical"
done
