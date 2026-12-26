# Predict a Glyph-and-Bit Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the nine-bit board after one specified click. Use the clicked button’s glyph and its original bit to select the rule, and distinguish a uniquely determined result from a provisional prediction.

## Possible Strategies
- If the exact branch is supplied, evaluate it directly on the pre-click board.
- If the branch must be inferred, compare full before-and-after boards for the same glyph and original bit. Test candidate rules against every relevant transition. Disagreement that affects only an off-board target does not prevent a unique prediction; disagreement about any in-bounds output bit does.

## Retrieved Lessons
- The single-click procedure evaluates all conditions and writes from the original board. A flip complements the target’s original bit; a set writes a fixed value. A target can be written without visibly changing.
- For P01 `g2` on `1`, H04 records G: `000001100 → 000001010`; H08 records E: `000111001 → 000100001`. Both clear the clicked cell. The immediate right neighbor changes `0 → 1` in H04 and `1 → 0` in H08. Toggling it fits both observations; always setting it to `1` or always clearing it does not.
- H01, H02, and H03 provide evidence for `g2` on `0`, not `g2` on `1`. Do not use one branch to fill gaps in the other.

## Execution Checklist
1. Validate nine binary digits in `ABCDEFGHI` order (`ABC / DEF / GHI`). For P01, confirm the glyph from the layout: `g1` at A, H, I; `g2` at E, F, G; `g3` at B, C, D. Read the clicked bit from the board and check it against any stated value.
2. Select the matching glyph-and-bit branch. For an inferred rule, replay the relevant observations and check the entire successor, not just the cells that changed.
3. Resolve each target by its row and column relative to the clicked cell. Discard off-board targets without wrapping. Compute all writes from the original board, apply them simultaneously to a copy, and preserve every untargeted bit. Do not trigger further clicks.
4. Verify the in-bounds writes and serialize the result in `ABCDEFGHI` order. Return one nine-bit successor if the evidence determines all nine bits; otherwise identify the unresolved in-bounds effect and label any candidate board as provisional.
5. For the supplied board `011001101`, F is `g2` and starts at `1`. Under the simple rule that clears F and toggles only its immediate right neighbor, the right target is clipped and the provisional result is `011000101`. That result is not uniquely determined: a rule that also clears the cell immediately above fits both records because those north neighbors were already `0`. On this board it would also clear C, yielding `010000101`.

## Cautions
A clipped target reveals nothing about what the rule would do at an in-bounds position. An unchanged bit does not prove it was untouched, and an unobserved branch is not a no-op. Goals, remaining clicks, and terminal rewards do not determine individual transitions. This is a prediction task; the supplied action space is empty.

Current observations and environment feedback always override this skill.