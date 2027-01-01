# AppPad on iPadOS 27, for ZEPETO in landscape

Reviewed 1 January 2027. Based on source code, public header dumps, binary comparisons, search excerpts of Apple's pages
and reports from one iPad Pro M2. No tweak was run for this review.

**Decision:** wait for, and ask for, official support in ZEPETO. AppPad is relevant, and a partial port looks plausible,
but it would be neither official nor proven stable. YAM Source publishes no port, diagnostic or experiment for it.

## What was observed

| System | Result |
|---|---|
| iPadOS 17.0 with AppPad | ZEPETO messages in full-screen landscape |
| iPadOS 27.0.1 without a tweak | ZEPETO World in full-screen landscape; home, shop, profile and other menus stay vertical |

## Why AppPad worked on iPadOS 17

1. It turned off the iPhone compatibility mode ("classic mode") for the app.
2. It made `wantsFullScreen` answer NO, so the app counted as one that supports iPad multitasking.
3. For such apps, the system does not ask each view controller for its orientations
   ([Apple](https://developer.apple.com/documentation/uikit/uiviewcontroller/supportedinterfaceorientations)), so screens
   limited to portrait can appear in landscape.

Steps 1 and 2 come from the code. That step 3 explains ZEPETO's behaviour is a deduction that fits the observation.

## What changed by iPadOS 27.0.1

| Hook in AppPad 1.1.3 | State | Evidence |
|---|---|---|
| `SBApplication _defaultClassicMode` | apparently still there | present in 26.6, no removal listed |
| `SBApplication _supportsApplicationType:` | apparently still there | same |
| `SBApplicationInfo _supportsApplicationType:` | apparently still there | same |
| `SBApplicationInfo disableClassicMode` | never matched: the method is `disablesClassicMode` | headers of iOS 14 and 17, binaries of 26.6 |
| `SBApplicationInfo wantsFullScreen` | **removed** during the 27.0 betas | 27.0 beta comparison |
| `-[UIApplication _shouldBigify]` | probably never had an effect: it is a class method | headers of iOS 14, 16, 17 and 26 |

Window resizing was also reworked, with new methods such as `supportsSceneResizing`. The comparisons are of iPhone
firmware, so an iPad may differ. AppPad cannot be expected to work unchanged.

Earlier versions of this page were wrong on two points: they called `wantsFullScreen` unnecessary for full screen, and
`SBApplicationInfo _supportsApplicationType:` missing.

## The official way

Only ZEPETO's developer can provide it. What Apple says:

- An iPhone-only app on iPad is fully resizable, and its supported orientations are a preference, not a limit
  ([WWDC26, session 278](https://developer.apple.com/videos/play/wwdc2026/278/)).
- With the iOS 27 SDK, `UIRequiresFullScreen` no longer opts out of resizing
  ([TN3192](https://developer.apple.com/documentation/technotes/tn3192-migrating-your-app-from-the-deprecated-uirequiresfullscreen-key)).
- From April 2027, uploads to App Store Connect must be built with the iOS 27 SDK or later
  ([Apple Developer News](https://developer.apple.com/news/?id=k1mtkt1k)).

A ZEPETO update built this way should be resizable without a tweak. Apple does not promise that its layout, buttons and
keyboard will be well placed: that is up to ZEPETO. No date is known for such an update.

## Why no port is published

- jinsb itself relies on a kernel vulnerability, so nothing that runs on it is an official solution.
- The port would change private SpringBoard methods. A mistake can crash SpringBoard.
- It could disturb ZEPETO World, which works today.
- It is untested on iPadOS 27.

If this is ever reconsidered: ZEPETO is not modified or entered, its protections are not bypassed, AppPad's MIT notice
("Copyright (c) 2020 - 2026 PoomSmart") is kept, and nothing enters the catalogue without `source/verified.json`.

## Checks when ZEPETO is updated

All of them are done with the iPad in landscape; none needs it to be turned.

1. Open ZEPETO, then drag the bottom-right corner of its window to make it wider.
2. Open a conversation: text and pictures are not stretched.
3. Open the keyboard: the text field and the send button stay visible and respond where they are drawn.
4. Open a World: it still fills the screen in landscape.
