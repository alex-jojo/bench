# Predict a Glyph Click Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next 3×3 binary board after one specified click. Return the nine-bit successor in `ABCDEFGHI` order, distinguishing a well-supported prediction from an undetermined result.

## Possible Strategies
Use an explicit rule when one is supplied. Otherwise, compare recorded transitions for the same glyph and original clicked bit. Translate observed changes into offsets from the clicked cell, and test candidate rules against the full recorded boards. Examples where a neighbor starts at both `0` and `1` can distinguish a flip from a fixed-value write.

## Retrieved Lessons
The single-click method separates rule selection from board transformation. For P01’s `g3` branch on an original `1`, the simplest rule that fits the combined evidence is to clear the clicked cell and flip its immediate left neighbor, if present.

- H01 records B changing `011010011` to `101010011`: B clears and its left neighbor A goes from `0` to `1`.
- H03 records C changing `111001000` to `100001000`: C clears and its left neighbor B goes from `1` to `0`. Together, H01 and H03 rule out both always clearing and always setting the left neighbor. H08 independently records a `0`-to-`1` change to C’s left.
- H02’s `g3` click on D at `1` is consistent with the same rule: D clears, and its left neighbor is off-board. It does not establish a self-only rule. H04’s `g3` examples start at `0` and do not test this branch.

## Execution Checklist
1. Validate the nine-bit input as `ABC / DEF / GHI`. Check that the button, coordinates, glyph, and stated bit agree with the input and tile map. In P01, `g1` is on A/H/I, `g2` on E/F/G, and `g3` on B/C/D.
2. Select the branch using the clicked cell’s original bit. If no applicable rule is supported, treat the result as undetermined. If plausible rules yield different boards, distinguish a provisional prediction from a uniquely determined result.
3. Resolve each target by row and column, discarding off-board targets without wrapping. Compute every write from the original board, then apply the writes simultaneously. Leave untargeted cells unchanged and do not trigger further clicks.
4. Check that each write matches the selected branch and that the output contains exactly nine bits in `ABCDEFGHI` order. For the supplied case, B in `110000100` is `g3` at `1`. The supported rule clears B and flips A from `1` to `0`, yielding the provisional successor `000000100`.

## Cautions
An unchanged cell may have been assigned the value it already held, and edge examples cannot reveal clipped effects. Matching recorded examples supports a rule without proving it for every board. Do not borrow behavior from the opposite-bit branch or assume that the goal, remaining clicks, or terminal reward affects the transition.

Current observations and environment feedback always override this skill.