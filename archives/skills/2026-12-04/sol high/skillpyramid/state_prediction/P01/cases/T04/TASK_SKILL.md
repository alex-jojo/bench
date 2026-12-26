# Predict a Single Glyph Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the nine-bit board after one hypothetical click. Distinguish a successor determined by a supplied rule from a provisional prediction based on recorded transitions.

## Possible Strategies
Use an explicit transition rule when one is supplied. Otherwise, compare recorded before-and-after boards for the same glyph and original clicked bit. Prefer the simplest rule consistent with those observations for a best-effort prediction. If plausible alternatives would change the requested successor, label the prediction provisional. If no matching rule or evidence supports a prediction, leave the result undetermined.

## Retrieved Lessons
The single-click workflow selects the branch using the clicked cell’s original bit. Resolve targets relative to the clicked cell, discard out-of-bounds targets without wrapping, and evaluate all conditions and writes against the original board. A flip complements the original target bit; a set writes the stated value. Apply the writes simultaneously, preserve untargeted cells, and do not trigger chained clicks.

For P01 `g1` starting at `0`, the simplest supported rule is to set only the clicked cell to `1`. H04 provides the closest example: at I, `000001010` became `000001011`. H03 and H02 observed the same clicked-cell-only change at A, and H01 observed it at H. These examples support the working rule across all three `g1` positions, but do not establish it for every board. H08’s example at I started at `1`, so it does not test the `0` branch.

## Execution Checklist
1. Read the input as exactly nine binary digits in `ABCDEFGHI` order (`ABC / DEF / GHI`). Confirm the button’s position, glyph, and original bit. In P01, A/H/I are `g1`, E/F/G are `g2`, and B/C/D are `g3`.
2. Select the matching glyph-and-bit branch. Check whether the supporting examples tested the in-bounds neighbors and starting values that matter for this board.
3. Compute the successor from the original board. Verify that it has nine bits in the same order, that each in-bounds write matches the chosen rule, and that all untargeted bits are unchanged.
4. For the supplied board `111100100`, I is the ninth bit and starts at `0`. The working `g1/0` rule changes only I, giving the provisional successor `111100101`.

## Cautions
An unchanged bit may have been written to its existing value, and a corner observation cannot reveal effects aimed off-board. In H04’s I example, F and H both started at `1`; both start at `0` in the supplied board. Do not treat the H04 match as proof that all conditional neighbor effects are absent. Do not borrow a rule from the opposite bit branch or infer transition behavior from the goal, remaining clicks, or terminal reward.

Current observations and environment feedback always override this skill.