set -e
# usage: build.sh VERSION_CODE VERSION_NAME  (needs KS_FILE, KS_PASS)
BT=$(ls -d $ANDROID_HOME/build-tools/34* | head -1); PL=$ANDROID_HOME/platforms/android-34/android.jar
rm -rf out; mkdir -p out/gen out/cls
cd android
$BT/aapt2 compile --dir res -o ../out/res.zip
$BT/aapt2 link -o ../out/base.apk -I $PL --manifest AndroidManifest.xml --java ../out/gen ../out/res.zip --min-sdk-version 24 --target-sdk-version 34 --version-code $1 --version-name $2
javac -encoding UTF-8 -source 8 -target 8 -classpath $PL -d ../out/cls $(find src ../out/gen -name '*.java') 2>&1 | grep -v warning || true
$BT/d8 --lib $PL --output ../out ../out/cls/com/masrofi/app/*.class
cd ../out; cp base.apk app.apk; zip -q -j app.apk classes.dex
(cd ../android && zip -q -r ../out/app.apk assets)
$BT/zipalign -f 4 app.apk aligned.apk
$BT/apksigner sign --ks "$KS_FILE" --ks-pass env:KS_PASS --key-pass env:KS_PASS --out masrofi.apk aligned.apk
$BT/apksigner verify masrofi.apk
