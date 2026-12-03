# Predict a P01 Glyph-and-Bit Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the nine-bit successor of a 3×3 board after one specified click. Keep the evidence for a rule separate from the calculation that applies it.

## Possible Strategies
Identify the branch by the clicked glyph and its pre-click bit. Compare full before-and-after boards for that branch, aligning neighbors by their offsets from the clicked cell. When a flip and a fixed-value write both explain one observation, look for another observation where the target starts at the opposite bit.

## Retrieved Lessons
- **`apply-single-click-rule`:** Evaluate conditions and compute all writes from the original board. Apply the writes simultaneously, clip out-of-bounds targets without wrapping, and preserve untargeted bits.
- **`state-prediction-p01-h04` and `state-prediction-p01-h08`:** Together they support a provisional rule for `g2` clicked at `1`: clear the clicked cell and flip its immediate right neighbor if present. In H04, clicking G changed `000001100` to `000001010`: G cleared and H went from `0` to `1`. In H08, clicking E changed `000111001` to `000100001`: E cleared and F went from `1` to `0`. Neither a self-only rule nor a single fixed value for the right neighbor fits both observations. The flip rule reproduces both full successor boards.
- **`state-prediction-p01-h03`, `state-prediction-p01-h01`, and `state-prediction-p01-h02`:** Their `g2` observations start at `0`, so they do not establish or contradict the rule for `g2` clicked at `1`. A branch missing from one trajectory may be covered by another.

## Execution Checklist
1. Validate nine binary digits in `ABCDEFGHI` order (`ABC / DEF / GHI`). Locate the specified button and read its bit before making any changes. For P01, `g1` is on A, H, I; `g2` is on E, F, G; and `g3` is on B, C, D.
2. Select the matching glyph-and-bit rule. Check that it reproduces the full recorded successors for that branch. If the evidence is missing or materially conflicting for the query, state what remains undetermined rather than assuming a no-op or borrowing the opposite-bit branch.
3. Resolve targets by row and column. Compute the writes from the original board, apply them together, and verify that every untargeted bit stayed unchanged. Return the nine-bit prediction in `ABCDEFGHI` order.
4. For the supplied query, `110011110` puts G at `1` and H, its immediate right neighbor, at `1`. The supported `g2` rule clears G and flips H to `0`. The predicted successor is `110011000`.

## Cautions
The observations support the provisional rule but do not exclude every conditional effect on untested boards. A clipped target reveals nothing about what would happen if it were in bounds, and an unchanged bit may have been assigned its existing value. Do not trigger chained clicks or use the goal, remaining clicks, or terminal reward to infer individual transitions. The empty action space calls for prediction only.

Current observations and environment feedback always override this skill.