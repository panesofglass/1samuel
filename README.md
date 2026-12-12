# 1 Samuel

Study notes and a reveal.js slide deck on 1 Samuel. The deck follows the
BibleProject "1 Samuel" video: the cycle of judges, the rise of Samuel, the
demand for a king, and the rise and fall of Saul.

## Layout

| Path | What it is |
| --- | --- |
| `Notes/` | Source notes and the BibleProject transcript (PDF) |
| `deck/build_deck.py` | Builds `deck/slides.html` from the notes |
| `deck/slides.html` | Generated deck (not tracked on `main`) |
| `deck/figures/` | Poster art plus generated SVG previews |
| `deck/vendor/` | Vendored reveal.js |
| `deck/test_deck.py` | Build tests |
| `scripts/publish-deck.sh` | Build, test, force-push to `gh-pages` |
| `.github/workflows/pages.yml` | Builds and deploys the deck on every push to `main` |

## Build

```
cd deck
python build_deck.py
```

## Test

```
cd deck
python -m unittest -q test_deck
```

## Publish

Every push to `main` runs the workflow and deploys `deck/` to the `gh-pages`
orphan branch. Set the repo Pages source to `gh-pages` once under
Settings, Pages, Branch.

To publish from a local checkout instead:

```
bash scripts/publish-deck.sh
```

## License

| Part | License |
| --- | --- |
| Notes, deck, and figures (`Notes/`, `deck/slides.html`, `deck/figures/`, `deck/deck.css`) | CC BY-SA 4.0, see `LICENSE` |
| Build script and tests (`deck/build_deck.py`, `deck/test_deck.py`, `scripts/`) | MIT, see `LICENSE-MIT` |

CC BY-SA 4.0 matches the license of the source material. BibleProject
publishes its video, notes, and poster art under CC BY-SA 4.0. ShareAlike
keeps the derived notes and deck under the same terms.

## Credits

| Work | Author | License |
| --- | --- | --- |
| "1 Samuel" video, notes, poster art | BibleProject | CC BY-SA 4.0 |
| reveal.js | Hakim El Hattab and contributors | MIT |
