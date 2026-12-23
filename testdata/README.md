# Test data

`themes/` holds every template (`*.html`) of the themes bundled with the Scala
[juicer](https://github.com/edadma/juicer), from `docs/themes` at commit `464dbd7`, under the same
license as this repository. `tests_host.sysl` checks that each one parses and calls only functions
that juicer defines.

`images/` holds small images that `tests_images.sysl` cannot make for itself. Each is four quarters,
red and green over blue and white, 48 by 32 pixels as stored:

| File | Made with |
|---|---|
| `still.avif`, `turn-<irot>-<imir>.avif` | `avifenc -q 90 -y 444`, with `--irot` and `--imir`; `n` is no mirror |
| `cropped.avif` | the same with `--crop 24,0,24,16` |
| `p3.avif` | the same with `--cicp 12/13/6`, the codes of Display P3 |
| `animated.*` | two frames, the second the negative of the first: `avifenc`, ImageMagick, and `ffmpeg` for the PNG |
| `still.gif` | ImageMagick, the top left quarter transparent |
