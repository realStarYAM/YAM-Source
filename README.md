<p align="center"><img src="source/icon.png" width="120" alt="YAM Source"></p>
<h1 align="center">YAM Source</h1>
<p align="center">
<img src="https://img.shields.io/badge/source-jinsb-FF7A00?labelColor=0B0B0B" alt="Source for jinsb">
<img src="https://img.shields.io/badge/tweaks-verified_only-FF7A00?labelColor=0B0B0B" alt="Verified tweaks only">
</p>

A tweak source for [jinsb](https://github.com/34306/jinsb), which runs JavaScript tweaks on iOS and iPadOS 27.
It is not a Cydia or Sileo repository. **No tweaks are listed yet.**

## Add the source

In jinsb, open the Sources tab and add `https://realstaryam.github.io/YAM-Source`.

## First-time setup

1. In this repository's Settings > Pages, set Source to **GitHub Actions**.
2. Push to `main`. The "Publish source" workflow builds and deploys the site.

## Add a tweak

1. Create `source/tweaks/<Name>/` with `package.json`, `tweak.js` and, optionally, `icon.png`. The format is in
   jinsb's [source_template](https://github.com/34306/jinsb/tree/main/source_template).
2. Test it on a real device.
3. Record the test in `source/verified.json`:

   ```json
   { "com.example.id": { "version": "1.0", "sha256": "<sha256 of tweak.js>", "tested": "<device, OS version, date>" } }
   ```

The build stops if a tweak is unlisted or its script has changed since it was tested.

## Build locally

    git clone https://github.com/34306/jinsb upstream
    git -C upstream checkout 388ee8c595b944d7ebfc4193faa67a1845eb02a7
    python3 tools/build_site.py upstream/tools/make_source.py public

## Colours

Black `#0B0B0B`, orange `#FF7A00`, text `#F5F5F5`.

## More

- [AppPad on iPadOS 27: feasibility](docs/apppad-feasibility.md)
- [Third-party credits and licences](THIRD_PARTY.md)

## Licence

YAM Source's own files are under the [MIT licence](LICENSE). Third-party projects keep their own licences.
