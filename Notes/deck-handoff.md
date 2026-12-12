# 1 Samuel presentation handoff

## Current state

The presentation is a visual, typology-focused overview for about 15 minutes. Keep projected text to short labels and references. Put brief bullet highlights in speaker notes.

The approved chiasm previews are in `deck/figures/previews/`:

1. `01-1-samuel.svg`: 1 and 2 Samuel as one complete chiasm.
2. `02-samuel-inverted.svg`: Samuel above an inverted 1 and 2 Kings chiasm.
3. `03-samuel-kings-continuous.svg`: Samuel and Kings joined as a flattened continuous chiasm, with office and house labels.
4. `04-exodus-judges-stacked.svg`: add Exodus through Judges above the joined arc.
5. `05-genesis-stacked.svg`: add Genesis 12–50 above both.
6. `06-samuel-luke-acts.svg`: zoom back to Samuel compared with Luke and Acts.

All six chiasm previews have chiastic letter labels. Keep the approved shapes and labels. Speaker-note files exist for previews 03–06.

The two opening timelines are approved:

- `opening-02-cycles.svg`: Samuel, Saul, and David overlap across the chapters of 1 Samuel. Samuel and Saul start and end on the axis. David starts on the axis and rises to the end.
- `opening-03-samson-samuel.svg`: historical chronology, not a book timeline. Eli starts about 20 years before the estimated births of Samson and Samuel. Eli and Samson start and end on the axis. Samuel rises to the end. Mark the birth and Nazirite parallels, Aphek, Dagon’s temple, and Ebenezer. Do not add an “Ark returned” point. Dates are approximate. Samson is explicitly called a Nazirite; Hannah’s vow about Samuel’s hair is a parallel, not the same explicit label. See `Notes/judges-1samuel.md`.

`opening-01-title.svg` and its notes exist, but the user has not explicitly approved that title preview. Check its arcs and notes against the overlapping-cycle correction before use.

The existing `deck/1 Samuel.md` and `deck/slides.html` still contain the old deck. The new previews are not integrated.

## Remaining illustrations

Create and show the next illustration, then wait for review. The user prefers SVGs opened in Edge. Do not claim an image was shown just because a Markdown image link was sent.

- Benjamin and Gibeah: link Saul’s tribe to Judges 19–21 and its near destruction.
- Pharaoh and Moses compared with Saul and David.
- Height comparison: plain shadow profiles, not cartoons or realistic figures. Saul is one head taller than Israelites but shorter than Goliath. Include the Benjamin connection.
- The people’s choice versus God’s choice: outward appearance versus the heart.
- Closing application: the true king and the reversals in Jesus. Jesus is crowned and enthroned on the cross. What looks like exile becomes the means of restoring creation under God’s kingdom. Contrast doing right in one’s own eyes with what is right in God’s eyes.

The user may choose a different next illustration. Honor the latest review request before continuing.

## Deck integration after illustration review

Use the order: overlapping Samuel, Saul, and David arcs; Judges connections including the historical timeline and Benjamin; Exodus and height comparisons; the people's choice; then the six approved progressive chiasm views; close with application. Keep the Samuel and Luke–Acts comparison separate from the broader Genesis and Exodus layers. Keep citations on slides or in speaker notes, and give the office and house points clear notes.

Use `deck/build_deck.py`, `deck/deck.css`, and `deck/test_deck.py` as starting points. Inspect the existing deck and tests before changing them. Some tests reflect old plans or missing illustrations, so check their meaning rather than weakening them to pass. Run the build and relevant tests. Inspect the rendered deck and speaker notes.

`deck/figures/previews/make_previews.py` generates multiple previews at once. Running its main function may rewrite approved SVGs. Avoid unintended changes; generate targeted outputs or compare before and after.

The project folder is not a Git repository. Do not assume `git status` can report its changes.
