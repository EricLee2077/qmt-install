#!/usr/bin/env bash
# Run as the dedicated Linux user, only after confirming isolated networking.
set -euo pipefail
umask 077
[[ $# == 1 && $1 == --private-network && $(uname -s) == Linux && $HOME == /* ]] ||
  { echo 'Requires a private Linux host and --private-network' >&2; exit 2; }
for cmd in curl flock diff sha256sum cmp python3; do command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 1; }; done
python3 -I -c 'import sys; sys.exit(sys.version_info < (3,9))'
tag=install-2.7.22-r1
base="$HOME/.local/share/qmt-$tag"
mkdir -p "$base"
cd "$base"
exec 9>.lock
flock -n 9 || { echo 'QMT setup is already running' >&2; exit 1; }
tmp=$(mktemp -d "$base/.stage.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
get(){ curl -qfsSL --proto '=https' --connect-timeout 10 --max-time 90 --retry 1 -o "$2" "$1"; }
zip=QMT-2.7.22.zip
get "https://raw.githubusercontent.com/EricLee2077/qmt-install/$tag/SHA256SUMS" "$tmp/check"
grep -Ex '[0-9a-f]{64}  QMT-2\.7\.22\.zip' "$tmp/check" > "$tmp/sha"
if [[ ! -f $zip ]]; then
  get "https://github.com/EricLee2077/qmt-install/releases/download/$tag/$zip" "$tmp/$zip"
  (cd "$tmp"; sha256sum -c sha)
  mv "$tmp/$zip" .
fi
sha256sum -c "$tmp/sha"
python3 -I -m zipfile -e "$zip" "$tmp"
kit=QMT-2.7.22
if [[ -e $kit || -L $kit ]]; then
  [[ ! -L $kit ]] && diff -qr --no-dereference "$tmp/$kit" "$kit" || { echo 'Existing kit differs. Stop.' >&2; exit 1; }
else
  mv "$tmp/$kit" .
fi
bash "$kit/deploy/setup.sh" --private-network 9>&-
echo "Kit: $base/$kit"
