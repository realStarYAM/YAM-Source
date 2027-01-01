# AppPad on iPadOS 27, for ZEPETO in full screen

Reviewed 1 January 2027 by reading source code. Nothing was run on a device.

**Verdict:** AppPad cannot be installed as it is. A partial port to jinsb is plausible but unproven, and the half of
AppPad that runs inside the app is the main blocker. Do not publish a port until it has been tested.

## What AppPad 1.1.3 does

| Process | Hook | Effect |
|---|---|---|
| SpringBoard | `SBApplicationInfo disableClassicMode` returns YES | no iPhone compatibility mode |
| SpringBoard | `SBApplicationInfo wantsFullScreen` returns NO | allows Split View and Slide Over |
| SpringBoard | `_supportsApplicationType:` on `SBApplicationInfo` and `SBApplication` | iPad type is answered as iPhone type |
| SpringBoard | `SBApplication _defaultClassicMode` returns 0 | no classic mode |
| The app | `UIApplication _shouldBigify` returns YES | private UIKit scaling decision |

## Blockers

1. **Packaging.** AppPad is a compiled Theos tweak that needs MobileSubstrate, PreferenceLoader and AltList. jinsb
   sources carry JavaScript, so it has to be rewritten.
2. **Timing.** jinsb enters an app that is already running, and waits four seconds after starting one itself.
   `_shouldBigify` is probably consulted during launch, so a hook may come too late. It also ends with the app.
3. **Unknown selectors.** Nobody has confirmed here that these private methods still exist on iPadOS 27.
4. **Threads.** A jinsb `hook` runs only for main-thread calls. `always` covers every thread but cannot pick out one
   app, so it would change every app.
5. **ZEPETO itself.** Its interface may stay phone-shaped or be misplaced in a larger window. Its `UIDeviceFamily`, and any
   tamper checks, have not been inspected. Account action by ZEPETO is a possible risk.

## Requirements

- iPadOS 27.0 to 27.2.1, and jinsb installed directly with its arm64e build kept (not through LiveContainer).
- A test iPad: jinsb's own source notes kernel panics while entering apps.
- AppPad's MIT notice in any port.

## Try first

iPadOS 27 is reported to let iPhone-only apps be resized once their developer updates them for iOS 27. Check whether the
current ZEPETO already does this; if so, no tweak is needed.

## Test plan

1. On the iPad, read `UIDeviceFamily` from ZEPETO's Info.plist.
2. In jinsb, confirm the SpringBoard classes and selectors with `cls("SBApplicationInfo")._shortMethodDescription()`.
3. Port only the SpringBoard hooks, limited to ZEPETO's bundle id. Respring, then start ZEPETO fresh.
4. Check launch, rotation, touch positions, camera, keyboard, and that other apps are unchanged.
5. Consider the `_shouldBigify` half only if step 3 is not enough.
