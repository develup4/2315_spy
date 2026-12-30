#!/bin/bash
# Rebuilds the game from the original Unity project. Output: build/www (playable page) and build/*.apk
set -e
cd "$(dirname "$0")"; mkdir -p build
[ -d node_modules ] || npm install
# 1. scenes, prefabs, materials and animations -> JSON
D=Assets/2315Spy/Scene
python3 tools/export.py ../unity build/scenes.json $D/TeamLogo.unity $D/Title.unity "$D/StageChoice(FirstSection).unity" "$D/StageChoice(SecondSection).unity" $D/Scene01.unity | grep missing
# 2. C# -> JavaScript
python3 tools/cs2js.py build/scripts.js $(find ../unity/Assets/2315Spy/Scripts -name '*.cs' | grep -v SenserActivate | sort)
# 3. pack art, sounds, runtime and scripts into one page
python3 tools/build.py
# 4. APK (skip with: ./build.sh web)
[ "$1" = web ] || bash android/make.sh
