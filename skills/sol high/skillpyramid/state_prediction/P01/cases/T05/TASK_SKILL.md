# Predict a Glyph Click Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the nine-bit successor of a single indicated click on P01’s 3×3 binary board. Distinguish a supported working prediction from a uniquely determined result.

## Possible Strategies
Use the clicked tile’s glyph and original bit to select a rule branch. Compare before-and-after boards for that exact branch before applying a rule from any one trajectory. Prefer a simple rule that fits all relevant records, and check whether other plausible rules would produce a different board on the current input.

## Retrieved Lessons
- **apply-single-click-rule:** Resolve targets relative to the clicked tile, clip out-of-bounds targets without wrapping, compute every write from the original board, and apply the writes simultaneously. Preserve untargeted bits and do not trigger chained clicks.
- **state-prediction-p01-h04** and **state-prediction-p01-h08:** On a `g2` click starting at `1`, H04 shows G clearing and H changing from `0` to `1` (`000001100` → `000001010`). H08 shows E clearing and F changing from `1` to `0` (`000111001` → `000100001`). Neither fixed-value write to the right fits both examples. The simplest joint rule is to clear the clicked cell and flip its immediate right neighbor, if present.
- **state-prediction-p01-h03**, **state-prediction-p01-h01**, and **state-prediction-p01-h02:** Their `g2` clicks starting at `0` do not establish behavior for `g2` clicks starting at `1`. An unobserved branch is not a no-op, and an unchanged bit may have been written to its existing value.

## Execution Checklist
1. Verify that the input contains nine binary digits in row-major order (`ABC / DEF / GHI`). On P01, A/H/I are `g1`, E/F/G are `g2`, and B/C/D are `g3`. Read the clicked bit directly from the original board and check it against any stated value.
2. Select evidence for that glyph and starting bit. For `g2/1`, use self-clear plus right-neighbor flip as the working rule unless stronger evidence supersedes it. The immediate right target is one column over in the same row; it is absent in column 3.
3. Compute the writes from the original board, apply them simultaneously to a copy, and verify that every untargeted bit is preserved. For `101110101` at G, the working rule clears G and flips H from `0` to `1`, yielding `101110011`.
4. Return the successor in `ABCDEFGHI` order. If the evidence supports a working prediction but does not establish a unique result, label it provisional and identify the unresolved effect. In this example the cell above the clicked tile was `0` in both records, so an additional upward clear would fit both but would also clear D in the query. If no applicable rule is supported, report the result as undetermined rather than guessing.

## Cautions
Agreement with recorded boards establishes consistency, not uniqueness. A clipped target or a write that leaves a bit unchanged does not rule out the underlying effect. Goals, remaining clicks, and terminal reward do not affect the single-click transition; the before-and-after boards are the evidence.

Current observations and environment feedback always override this skill.