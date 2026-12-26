"""Check the DM Player source ZIP before extracting it. Requires Python 3."""
import sys
from pathlib import PurePosixPath
from zipfile import ZipFile
from xml.etree import ElementTree


def check(path):
    root = "PlayForge-Android/"
    with ZipFile(path) as archive:
        seen = set()
        for item in archive.infolist():
            name = item.filename
            parts = PurePosixPath(name).parts
            if (not name.startswith(root) or ".." in parts or "\\" in name
                    or (item.external_attr >> 16) & 0o170000 == 0o120000):
                raise ValueError(f"Unexpected archive path: {name}")
            if name in seen or name.endswith((".jks", ".keystore", "local.properties")):
                raise ValueError(f"Duplicate or local-only file: {name}")
            seen.add(name)
        for required in ("settings.gradle.kts", "build.gradle.kts", "app/build.gradle.kts"):
            archive.getinfo(root + required)
        bad = archive.testzip()
        if bad:
            raise ValueError(f"Failed CRC check: {bad}")
        main = root + "app/src/main/"
        for name in seen:
            if name.startswith(main) and name.endswith(".xml"):
                ElementTree.fromstring(archive.read(name))
        manifest = ElementTree.fromstring(archive.read(main + "AndroidManifest.xml"))
        android = "{http://schemas.android.com/apk/res/android}"
        for node in manifest:
            if node.tag.startswith("uses-permission") and node.get(android + "name") == "android.permission.INTERNET":
                raise ValueError("Source manifest requests INTERNET")
        if manifest.find("application").get(android + "allowBackup") != "false":
            raise ValueError("Expected explicit allowBackup=false")
        print("Passed archive, XML and source manifest checks. Verify merged APK separately.")


if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "DM-Player-Android.zip")
