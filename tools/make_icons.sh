#!/usr/bin/env bash
# Render PNG icons, favicon.ico and the social-share image from the SVG sources.
# Needs rsvg-convert and ImageMagick. Run from the project root after tools/make_art.py:
#   bash tools/make_icons.sh
set -euo pipefail
cd "$(dirname "$0")/.."

# Let rsvg find Samarkhan for the share image without installing it system-wide.
fc_dir=$(mktemp -d)
trap 'rm -rf "$fc_dir"' EXIT
cat > "$fc_dir/fonts.conf" <<EOF
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>
  <dir>$PWD/assets/fonts</dir>
  <cachedir>$fc_dir/cache</cachedir>
</fontconfig>
EOF
export FONTCONFIG_FILE="$fc_dir/fonts.conf"

# Icons sit on an ivory disc so they read on any background.
icon() {
  local size=$1 out=$2 pad=$(( $1 / 8 ))
  rsvg-convert -w $(( size - 2 * pad )) -h $(( size - 2 * pad )) favicon.svg |
    magick -size "${size}x${size}" xc:'#fdf7f0' - -gravity center -composite "$out"
}

icon 180 apple-touch-icon.png
icon 192 assets/img/icon-192.png
icon 512 assets/img/icon-512.png

rsvg-convert -w 48 -h 48 favicon.svg -o "$fc_dir/48.png"
magick "$fc_dir/48.png" -define icon:auto-resize=48,32,16 favicon.ico

rsvg-convert tools/og-image.svg -o assets/img/og-image.png
magick assets/img/og-image.png -strip -quality 90 PNG8:assets/img/og-image.png 2>/dev/null || true

ls -la apple-touch-icon.png favicon.ico assets/img/icon-*.png assets/img/og-image.png
