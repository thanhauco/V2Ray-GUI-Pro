#!/bin/bash

Arch="$1"
OutputPath="$2"
Version="$3"

FileName="V2Ray GUI Pro-${Arch}.zip"
wget -nv -O $FileName "https://github.com/thanhauco/V2Ray GUI Pro-core-bin/raw/refs/heads/master/$FileName"
7z x $FileName
cp -rf V2Ray GUI Pro-${Arch}/* $OutputPath

PackagePath="V2Ray GUI Pro-Package-${Arch}"
mkdir -p "$PackagePath/V2Ray GUI Pro.app/Contents/Resources"
cp -rf "$OutputPath" "$PackagePath/V2Ray GUI Pro.app/Contents/MacOS"
cp -f "$PackagePath/V2Ray GUI Pro.app/Contents/MacOS/V2Ray GUI Pro.icns" "$PackagePath/V2Ray GUI Pro.app/Contents/Resources/AppIcon.icns"
echo "When this file exists, app will not store configs under this folder" > "$PackagePath/V2Ray GUI Pro.app/Contents/MacOS/NotStoreConfigHere.txt"
chmod +x "$PackagePath/V2Ray GUI Pro.app/Contents/MacOS/V2Ray GUI Pro"

cat >"$PackagePath/V2Ray GUI Pro.app/Contents/Info.plist" <<-EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleDevelopmentRegion</key>
  <string>English</string>
  <key>CFBundleDisplayName</key>
  <string>V2Ray GUI Pro</string>
  <key>CFBundleExecutable</key>
  <string>V2Ray GUI Pro</string>
  <key>CFBundleIconFile</key>
  <string>AppIcon</string>
  <key>CFBundleIconName</key>
  <string>AppIcon</string>
  <key>CFBundleIdentifier</key>
  <string>Thanh Vu.V2Ray GUI Pro</string>
  <key>CFBundleName</key>
  <string>V2Ray GUI Pro</string>
  <key>CFBundlePackageType</key>
  <string>APPL</string>
  <key>CFBundleShortVersionString</key>
  <string>${Version}</string>
  <key>CSResourcesFileMapped</key>
  <true/>
  <key>NSHighResolutionCapable</key>
  <true/>
  <key>LSMinimumSystemVersion</key>
  <string>12.7</string>
</dict>
</plist>
EOF

create-dmg \
    --volname "V2Ray GUI Pro Installer" \
    --window-size 700 420 \
    --icon-size 100 \
    --icon "V2Ray GUI Pro.app" 160 185 \
    --hide-extension "V2Ray GUI Pro.app" \
    --app-drop-link 500 185 \
    "V2Ray GUI Pro-${Arch}.dmg" \
    "$PackagePath/V2Ray GUI Pro.app"
