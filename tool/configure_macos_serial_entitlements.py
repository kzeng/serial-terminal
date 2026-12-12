import plistlib
from pathlib import Path


ENTITLEMENT = "com.apple.security.device.serial"
ENTITLEMENT_FILES = (
    Path("macos/Runner/DebugProfile.entitlements"),
    Path("macos/Runner/Release.entitlements"),
)


for path in ENTITLEMENT_FILES:
    with path.open("rb") as source:
        entitlements = plistlib.load(source)

    entitlements[ENTITLEMENT] = True

    with path.open("wb") as destination:
        plistlib.dump(entitlements, destination, sort_keys=False)
