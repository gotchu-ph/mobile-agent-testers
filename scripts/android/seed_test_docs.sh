#!/usr/bin/env bash
# Seed synthetic JPG/PNG/PDF files on the emulator so document/photo pickers
# have real attachments to choose. Invoked by run_agent.sh before the agent starts.
set -uo pipefail
APP_ID="${1:-${APP_ID:-}}"
adb wait-for-device
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

printf '%s' '/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAP//////////////////////////////////////////////////////////////////////////////////////wAALCAABAAEBAREA/8QAFAABAAAAAAAAAAAAAAAAAAAACf/EABQQAQAAAAAAAAAAAAAAAAAAAAD/2gAIAQEAAD8AVN//2Q==' | base64 -d > "$TMP/fullqa_doc.jpg"
printf '%s' 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=' | base64 -d > "$TMP/fullqa_doc.png"
printf '%s' 'JVBERi0xLjQKMSAwIG9iago8PCAvVHlwZSAvQ2F0YWxvZyAvUGFnZXMgMiAwIFIgPj4KZW5kb2JqCjIgMCBvYmoKPDwgL1R5cGUgL1BhZ2VzIC9LaWRzIFszIDAgUl0gL0NvdW50IDEgPj4KZW5kb2JqCjMgMCBvYmoKPDwgL1R5cGUgL1BhZ2UgL1BhcmVudCAyIDAgUiAvTWVkaWFCb3ggWzAgMCAyMDAgMjAwXSAvQ29udGVudHMgNCAwIFIgL1Jlc291cmNlcyA8PCAvRm9udCA8PCAvRjEgNSAwIFIgPj4gPj4gPj4KZW5kb2JqCjQgMCBvYmoKPDwgL0xlbmd0aCA1MSA+PgpzdHJlYW0KQlQgL0YxIDE0IFRmIDIwIDEwMCBUZCAoRlVMTFFBIHRlc3QgZG9jdW1lbnQpIFRqIEVUCmVuZHN0cmVhbQplbmRvYmoKNSAwIG9iago8PCAvVHlwZSAvRm9udCAvU3VidHlwZSAvVHlwZTEgL0Jhc2VGb250IC9IZWx2ZXRpY2EgPj4KZW5kb2JqCnhyZWYKMCA2CjAwMDAwMDAwMDAgNjU1MzUgZiAKMDAwMDAwMDAwOSAwMDAwMCBuIAowMDAwMDAwMDU4IDAwMDAwIG4gCjAwMDAwMDAxMTUgMDAwMDAgbiAKMDAwMDAwMDI0MSAwMDAwMCBuIAowMDAwMDAwMzQyIDAwMDAwIG4gCnRyYWlsZXIKPDwgL1NpemUgNiAvUm9vdCAxIDAgUiA+PgpzdGFydHhyZWYKNDEyCiUlRU9GCg==' | base64 -d > "$TMP/fullqa_doc.pdf"

adb shell mkdir -p /sdcard/Pictures /sdcard/Download
for dir in /sdcard/Pictures /sdcard/Download; do
  for ext in jpg png pdf; do
    adb push "$TMP/fullqa_doc.$ext" "$dir/fullqa_doc.$ext" >/dev/null || true
    adb shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d "file://$dir/fullqa_doc.$ext" >/dev/null 2>&1 || true
  done
done
if [ -n "$APP_ID" ]; then
  for perm in android.permission.READ_MEDIA_IMAGES android.permission.READ_MEDIA_VISUAL_USER_SELECTED android.permission.READ_EXTERNAL_STORAGE; do
    adb shell pm grant "$APP_ID" "$perm" >/dev/null 2>&1 || true
  done
fi
echo "Seeded picker docs:"
adb shell ls /sdcard/Pictures /sdcard/Download 2>/dev/null | tr -d '\r' | grep -i fullqa || true
