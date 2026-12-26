# Predict a Single Glyph Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board after one specified click. Return nine bits in `ABCDEFGHI` order when the evidence supports a single successor; otherwise report that the result is undetermined.

## Possible Strategies
Read the board as `ABC / DEF / GHI`. Verify the selected button’s position and glyph, then read its bit from the original board. In P01, A, H, and I are `g1`; E, F, and G are `g2`; B, C, and D are `g3`. Select evidence for the matching glyph and original bit. Compare candidate rules against the recorded before-and-after boards. If surviving rules differ, check whether they produce different successors for the current input after boundary clipping.

## Retrieved Lessons
- **P01 `g3` on an original `1`:** The best-supported working rule clears the clicked cell and flips its immediate left neighbor, if present. H03 records C clearing while B goes `1 → 0`; H08 records C clearing while B goes `0 → 1`. Together these distinguish a flip from either fixed-value write to B. H01 also records B clearing while A goes `0 → 1`, supporting transfer across buttons with the same glyph.
- **Use boundary evidence carefully.** H02’s `g3` click on D at `1` changed only D. D has no left neighbor, so that observation fits the flip rule and does not establish a self-only rule. H04’s `g3` observations start at `0` and do not test the `1` branch.
- **Use the original board for every write.** A flip complements the original target bit; a clear writes `0`. Compute all in-bounds writes before applying them. Preserve every untargeted bit and do not chain clicks.

## Execution Checklist
1. Check that the input contains exactly nine binary digits and that the button, coordinates, glyph, and stated clicked bit agree with the board and tile layout.
2. Select the matching branch. Resolve relative targets by row and column, discarding off-board targets without wrapping into another row.
3. Apply all writes simultaneously to a copy of the original board. Verify the targeted bits against the rule and compare every untargeted bit with the input.
4. For T12, C at row 1, column 3 is `g3` and starts at `1` in `011001111`. Clear C and flip B from `1` to `0`; all other bits stay unchanged. The predicted successor is `000001111`.
5. Return the verified successor in `ABCDEFGHI` order. If the branch lacks evidence or supported alternatives produce different boards, report the result as undetermined. This is a prediction-only task; no environment action is required.

## Cautions
A working rule that fits the recordings is not proof against untested conditional effects. An unchanged bit may have been written to its existing value, and a clipped target cannot reveal what would happen in bounds. Do not borrow effects from the opposite pre-click bit or assume an unknown branch is a no-op. Goals, remaining clicks, and terminal reward do not determine individual transitions.

Current observations and environment feedback always override this skill.