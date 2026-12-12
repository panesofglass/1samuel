# 1 Samuel

Study notes and a reveal.js slide deck on 1 Samuel. The deck follows the
BibleProject "1 Samuel" video: the cycle of judges, the rise of Samuel, the
demand for a king, and the rise and fall of Saul.

## Layout

| Path | What it is |
| --- | --- |
| `Notes/` | Source notes and the BibleProject transcript (PDF) |
| `deck/build_deck.py` | Builds `deck/slides.html` from the notes |
| `deck/slides.html` | Generated deck (not tracked) |
| `deck/figures/` | Poster art (tracked) plus generated SVG previews (not tracked) |
| `deck/figures/previews/make_previews.py` | Builds the SVG previews from the poster art |
| `deck/vendor/` | Vendored reveal.js |
| `deck/test_deck.py`, `deck/figures/previews/test_previews.py` | Build tests |
| `scripts/build-deck.sh` | Build figures, build deck, run both test suites |
| `scripts/publish-deck.sh` | Build, then force-push the site to `gh-pages` |
| `.github/workflows/pages.yml` | Builds and deploys the deck on every push to `main` |

Both scripts run in git-bash on Windows and in any POSIX shell.

## Build

```
bash scripts/build-deck.sh
```

The script runs the same steps by hand:

```
cd deck/figures/previews && python make_previews.py
cd deck && python build_deck.py
```

The deck and the SVG previews are build output, so git does not track them.
The build makes them again on every run.

## Test

```
cd deck/figures/previews && python -m unittest -q test_previews
cd deck && python -m unittest -q test_deck
```

## Publish

Every push to `main` runs the workflow. It builds the figures and the deck,
then deploys the site to the `gh-pages` orphan branch. Set the repo Pages
source to `gh-pages` once under Settings, Pages, Branch.

To publish from a local checkout instead:

```
bash scripts/publish-deck.sh
```

## License

| Part | License |
| --- | --- |
| Notes, deck, and figures (`Notes/`, `deck/slides.html`, `deck/figures/`, `deck/deck.css`) | CC BY-SA 4.0, see `LICENSE` |
| Build script and tests (`deck/build_deck.py`, `deck/test_deck.py`, `deck/figures/previews/*.py`, `scripts/`) | MIT, see `LICENSE-MIT` |

CC BY-SA 4.0 matches the license of the source material. BibleProject
publishes its video, notes, and poster art under CC BY-SA 4.0. ShareAlike
keeps the derived notes and deck under the same terms.

## Credits

| Work | Author | License |
| --- | --- | --- |
| "1 Samuel" video, notes, poster art | BibleProject | CC BY-SA 4.0 |
| reveal.js | Hakim El Hattab and contributors | MIT |
