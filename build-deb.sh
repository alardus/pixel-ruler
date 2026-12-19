#!/bin/sh
set -eu
cd "$(dirname "$0")"
umask 022
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
chmod 755 "$root"
install -Dm644 packaging/control "$root/DEBIAN/control"
install -Dm755 ruler.py "$root/usr/bin/pixel-ruler"
install -Dm644 packaging/pixel-ruler.desktop "$root/usr/share/applications/pixel-ruler.desktop"
install -Dm644 packaging/pixel-ruler.svg "$root/usr/share/icons/hicolor/scalable/apps/pixel-ruler.svg"
dpkg-deb --root-owner-group --build "$root" .
