# Predict a Single Glyph Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board after one specified click. Return nine bits in `ABCDEFGHI` order when the evidence supports a single next board, or identify the unresolved effect when evidence-supported rules predict different boards.

## Possible Strategies
Use a supplied rule if one is available. Otherwise, compare recorded before-and-after boards for the same glyph and original clicked bit. Prefer observations that test the same relative neighbor with different starting values: seeing both `0 → 1` and `1 → 0` distinguishes a toggle from either fixed-value write.

## Retrieved Lessons
- `apply-single-click-rule` separates branch selection from application: calculate all writes from the original board, then apply them simultaneously without wrapping or triggering another click.
- For P01, the combined evidence supports this working rule for **g3 clicked at `1`**: clear the clicked cell and toggle its immediate left neighbor if present. In H03, clicking C changed `111001000` to `100001000`, so B went from `1` to `0`. In H08, clicking C changed `001000000` to `010000000`, so B went from `0` to `1`. Neither clearing nor setting the left neighbor fits both observations. H01 corroborates the toggle at B, where A went from `0` to `1`.
- H02 observed a g3 click at D that changed only D. This is consistent with the working rule because D is in the leftmost column; it does not support ignoring a left neighbor when one exists. H04's g3 observations started at `0` and do not test the `1` branch.

## Execution Checklist
1. Verify the input contains nine binary digits in row-major order: `ABC / DEF / GHI`. Identify the clicked button, its coordinates, its glyph, and its bit on the original board. In P01, g1 is on A, H, I; g2 on E, F, G; and g3 on B, C, D.
2. Select the rule for that glyph and original bit. If no rule is supported for that branch, or if evidence-supported alternatives give different successors, identify the uncertainty rather than assuming a no-op.
3. Locate each target by row and column. Omit out-of-bounds targets. Calculate each write from the original board: a toggle complements the original target bit, while a set writes the specified value. Apply the writes simultaneously to a copy and preserve every untargeted cell.
4. Verify that the result contains nine bits in `ABCDEFGHI` order and that all writes match the selected branch. For T11, `001100111` has C at `1` and its left neighbor B at `0`. The working rule clears C and sets B to `1` by toggling it, yielding `010100111`. This is a prediction only; no environment action is needed.

## Cautions
The working rule fits the recorded transitions but does not prove that there are no additional conditional effects. An unchanged bit may have been written to its existing value, and a clipped target provides no evidence about what would happen in bounds. Do not transfer effects between original-bit branches. The goal, remaining click budget, and terminal reward do not determine a transition.

Current observations and environment feedback always override this skill.