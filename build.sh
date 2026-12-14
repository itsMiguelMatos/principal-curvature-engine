#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build dist
find src/main/java -name "*.java" > build/sources.txt
javac --release 17 -encoding UTF-8 -d build @build/sources.txt
jar --create --file dist/app.jar --main-class io.miguel.geometry.Main -C build io
