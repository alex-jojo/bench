---
name: p01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Group recorded clicks by glyph and by the clicked cell’s bit on the pre-click board. For each group relevant to the prediction, cite the exact trace steps and full before-and-after boards in ABCDEFGHI order. Compare all nine cells and identify each changed cell, its offset from the clicked cell, and its direction of change (0→1 or 1→0). Use the observed clicked-cell outcome as the provisional prediction for that branch.

Compare the same in-bounds offsets across click positions and starting neighbor values. At a given offset, observing both 0→1 and 1→0 within the same branch supports a toggle over a fixed-value write; a single direction does not distinguish them. An unchanged in-bounds cell rules out a toggle for that observation but may still reflect a write of the value already present. An off-board offset supplies no evidence, and an unobserved glyph-and-bit branch is untested. State the simplest rule supported by the observations and name the specific missing observation that would distinguish any remaining alternatives.

Apply the provisional rule simultaneously to the original board. Clip off-board targets without wrapping, preserve all other cells, and do not chain clicks. Return the complete board in ABCDEFGHI order. Use terminal reward only to confirm whether the final board matched the goal; before-and-after pairs establish individual transitions even in failed attempts.