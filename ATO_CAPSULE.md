# JS Paint Ato Capsule

- Upstream: `1j01/jspaint`
- Pinned upstream commit: `53be67ab8c47cc0d2168899e7481bc04839c4c81`
- License: MIT (`LICENSE.txt`)
- Surface: Web
- Authentication: none
- External services: disabled by a Capsule-only CSP

The Ato overlay uses JS Paint's own image loading path to import the bundled
`ato-demo.png` into every fresh browser. It does not seed localStorage or
IndexedDB. Collaboration, Imgur, remote image search, fonts, and embedded
content are unavailable in this local-only Capsule.

The two Tracky Mouse website-only symlinks are omitted because v1 Capsule
sources reject symlinks. JS Paint loads Tracky Mouse directly from
`lib/tracky-mouse/core` and `lib/tracky-mouse/images`; its runtime assets remain
unchanged.

`tests/interactive.spec.js` proves that the demo canvas is nonblank, a brush
stroke changes its pixels, and Undo restores the previous pixels.
