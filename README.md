# Sum up 29 November 2026 world news in one image

Entry for make.fun bounty "Sum up 29 November's world news in one image"
($100, ends 1 Dec 2026 00:00 UTC).

## What the image shows

A newspaper-style front page, 1024x1024, dated Sunday 29 November 2026:

1. **Spain** — snap general election today, 38.7m voters, 350 Congress seats.
2. **Taiwan** — KMT wins 11 of 22 local races; nuclear referendum passes, 62% Yes.
3. **Strait of Hormuz** — two tankers explode after hitting mines near Khasab;
   Iran says the strait stays closed.
4. **Afghanistan, Kunar** — blast by a school kills 10, wounds 110, mostly children.
5. Also today: Macy's 100th Thanksgiving Parade steps off after a storm delay;
   Spain reach the Davis Cup final, beating Great Britain 2-0.

## How it works

`main.py` (Python 3, stdlib only, no network) copies the bundled
`asset.png` to `/output/entry.png`. Running it twice writes identical bytes.

```sh
python3 main.py
python3 main.py
sha256sum /output/entry.png  # same hash both times
```

`asset.png` was drawn locally with Pillow from the headlines above;
`render.py` in this folder is the drawing script, kept for transparency.
It is not needed to run the entry.
