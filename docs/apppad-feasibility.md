# AppPad on iPadOS 27, for ZEPETO in full screen

Reviewed 1 January 2027 by reading source code, public header dumps and search excerpts of Apple's pages. Nothing was
run on a device.

**Verdict:** try the native iPadOS 27 resizing first. AppPad cannot be installed as it is. A partial port to jinsb,
limited to SpringBoard, is plausible but unproven. No port is published here, and none will be until it has been tested.

## Native resizing on iPadOS 27

What Apple says:

- An iPhone-only app on iPad is fully resizable like an iPad app, but still runs with the phone interface idiom
  ([WWDC26, session 278](https://developer.apple.com/videos/play/wwdc2026/278/)).
- For apps built with the iOS 27 SDK or later, `UIRequiresFullScreen` no longer opts out of resizing; the scene is
  resized in discrete steps instead
  ([TN3192](https://developer.apple.com/documentation/technotes/tn3192-migrating-your-app-from-the-deprecated-uirequiresfullscreen-key)).
- From April 2027, iOS and iPadOS apps uploaded to App Store Connect must be built with the iOS 27 SDK or later
  ([Apple Developer News](https://developer.apple.com/news/?id=k1mtkt1k)). This concerns new uploads only.

What is not confirmed:

- That apps built with an older SDK stay at a fixed size. Secondary sources say so; no Apple statement was found.
- Which SDK the current ZEPETO was built with, and whether its layout adapts to a large window.

**To check on the iPad:** update ZEPETO, turn on Windowed Apps in Settings > Multitasking & Gestures, then drag the
bottom-right corner of its window. If it fills the screen correctly, no tweak is needed.

## What AppPad 1.1.3 hooks

Compared with public header dumps of iOS 14 and iOS 17. No iPadOS 27 headers were found, so all of this must be checked
again on the device.

| Hook in AppPad | In the iOS 14 and 17 headers | For a port |
|---|---|---|
| `SBApplication _defaultClassicMode` returns 0 | present | essential: no iPhone compatibility mode |
| `SBApplication _supportsApplicationType:` | present | useful: iPad type is answered as iPhone type |
| `SBApplicationInfo disableClassicMode` returns YES | the method is named `disablesClassicMode` | correct the name |
| `SBApplicationInfo _supportsApplicationType:` | not found | leave out |
| `SBApplicationInfo wantsFullScreen` returns NO | present | not needed: it concerns Split View and Slide Over |
| `-[UIApplication _shouldBigify]` returns YES | a class method, `+_shouldBigify` | probably has no effect; leave out |

An earlier version of this page called `_shouldBigify` the main blocker. That was wrong: a port can probably stay in
SpringBoard, without entering ZEPETO.

## AppPad and jinsb

| | AppPad | jinsb |
|---|---|---|
| Format | compiled Theos tweak | JavaScript |
| Needs | MobileSubstrate, PreferenceLoader, AltList | jinsb, installed directly with its arm64e build kept |
| Starts | with SpringBoard and each app | later, in a process that is already running |
| Lasts | across resprings | until the next respring |
| Threads | all | `hook`: main thread only. `always`: all, but for every app at once |

## Remaining limits

- **Private methods** may have changed in iPadOS 27.
- **Cached state.** SpringBoard stores a current classic mode for each app. Hooks installed later may not affect it until
  ZEPETO is closed and started again, if at all.
- **Threads.** A call off the main thread gets the original answer, so results may be inconsistent.
- **Layout.** ZEPETO may stay phone-shaped, stretched or badly placed.

## Risks

Levels are estimates, not measurements.

| Risk | Level | Precaution |
|---|---|---|
| SpringBoard crash | medium | few hooks, limited to ZEPETO's bundle id |
| Repeated crashes | low to medium | keep "Keep the tweaks running" off while testing |
| Kernel panic | low, but serious | do not enter ZEPETO: jinsb's source records three panics while entering apps |
| ZEPETO unstable, or touches misplaced | medium | switch the tweak off and respring |
| Action on the ZEPETO account | unknown | read its terms of use; they were not reviewed here |

## Rules for any port

- ZEPETO is not modified and its protections are not bypassed. If it refuses to run with jinsb active, the work stops.
- It carries AppPad's MIT notice, "Copyright (c) 2020 - 2026 PoomSmart", and says that it is an unofficial adaptation.
- It is tested from a private source, and enters YAM Source only through `source/verified.json`.

## Test plan

1. Do the native check above. Stop here if it works.
2. With a read-only script, check that the classes and methods exist on iPadOS 27.
3. Only then, try the SpringBoard hooks for ZEPETO alone. Close ZEPETO and start it again.
4. Check launch, rotation, touch positions, camera and keyboard, and that other apps are unchanged.
5. Switch the tweak off, respring, and check that everything is back to normal.
