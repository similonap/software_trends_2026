#!/usr/bin/env bash
# Bouwt korting.c en korting.rs en toont grootte, symbolen en leesbare strings (macOS).
# Gebruik: ./meet.sh <uitvoermap>
set -eu
U=${1:?geef een uitvoermap}
mkdir -p "$U"; U=$(cd "$U" && pwd)
cd "$(dirname "$0")"
clang -O2 korting.c -o "$U/c"
strip -o "$U/c-strip" "$U/c"
rustc -C opt-level=0 korting.rs -o "$U/rs-debug"
rustc -C opt-level=3 korting.rs -o "$U/rs"
rustc -C opt-level=3 -C strip=symbols korting.rs -o "$U/rs-strip"
rustc -C opt-level=3 -C strip=symbols -C lto=fat -C codegen-units=1 -C panic=abort korting.rs -o "$U/rs-hard"
for f in c c-strip rs-debug rs rs-strip rs-hard; do
  s=$(strings -a "$U/$f")
  printf '%-9s %8s bytes %5s symbolen | tekst %7s | .rs-paden %3s | "AP-2026" %s | %s\n' "$f" \
    "$(wc -c < "$U/$f" | tr -d ' ')" "$(nm "$U/$f" 2>/dev/null | wc -l | tr -d ' ')" \
    "$(size -m "$U/$f" | awk '/Section __text/{print $3}')" \
    "$(grep -c '\.rs' <<<"$s" || true)" "$(grep -c 'AP-2026' <<<"$s" || true)" "$("$U/$f" 150 AP-2026)"
done
