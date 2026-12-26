# Predict a Glyph Click Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next state of a 3×3 binary board after one specified click. Distinguish what the recorded transitions establish from what a provisional rule predicts.

## Possible Strategies
Select the rule by glyph and the clicked cell’s **original** bit. If no authoritative rule is supplied, compare recorded transitions for that exact branch. Translate changes into offsets from the clicked cell, then check whether competing rules fit the observations and whether they give different results on the target board.

## Retrieved Lessons
For P01, A/H/I are `g1`, E/F/G are `g2`, and B/C/D are `g3`. The single-click method evaluates every write on the original board, clips out-of-bounds targets, and applies the writes simultaneously.

For `g3` clicked on `1`, the simplest rule fitting the supplied observations is to **clear the clicked cell and flip its immediate left neighbor, if present**:

- H01 at B (`011010011` → `101010011`) and H08 at C (`001000000` → `010000000`) each show a left neighbor changing from `0` to `1`. These observations rule out clearing the left neighbor or changing only the clicked cell.
- H03 at C (`111001000` → `100001000`) shows a left neighbor changing from `1` to `0`. Together, the observations favor a flip over either fixed-value write.
- H02 at D shows only the clicked cell clearing, which is consistent with the left target being out of bounds. H04 covers `g3` on `0` and does not establish the `1` branch.

## Execution Checklist
1. Verify that the input has nine binary digits in `ABC / DEF / GHI` order. Check the button’s coordinates, glyph, and original bit against the observation.
2. Select the matching branch. When using a candidate rule, compare its full predicted boards with the recorded successors; do not check only which cells changed.
3. Evaluate each in-bounds write from the original board. A flip complements the target’s original bit; a fixed write assigns the stated value. Apply the writes simultaneously to a copy, preserve untargeted cells, and do not chain clicks.
4. Verify all nine output bits in `ABCDEFGHI` order. If evidence-compatible rules disagree on the target board, identify the unresolved effect and label any prediction from the simplest rule as provisional.
5. For T10, `010010111` places B at `1` and its left neighbor A at `0`. Clearing B and flipping A gives the provisional successor **`100010111`**. This is not uniquely established: an additional write setting the right neighbor to `1` when the original left neighbor exists and is `0` also fits the supplied records. It would leave C unchanged in H01’s B click, be clipped in the relevant C clicks, and not apply at D. On T10 it would instead give `101010111`.

## Cautions
A clipped target provides no evidence about an in-bounds write. An unchanged bit can hide a write of its existing value. Do not borrow rules from the opposite bit, treat an unresolved branch as a no-op, or infer a transition from the goal, click budget, or terminal reward.

Current observations and environment feedback always override this skill.