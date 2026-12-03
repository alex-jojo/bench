# Predict a Glyph-and-Bit Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board after one specified click on P01, or identify what the available evidence leaves undetermined. Read the nine bits in row-major `ABCDEFGHI` order (`ABC / DEF / GHI`). The P01 glyph groups are `g1` at A, H, I; `g2` at E, F, G; and `g3` at B, C, D.

## Possible Strategies
Separate rule inference from rule application. Identify the branch by glyph and original clicked bit, then compare before-and-after observations from that branch. Test candidate rules against the full recorded successors, not just the cells that changed. A rule need not be unique to determine the requested board, but the evidence-supported candidates must agree on that board before giving an unconditional prediction.

## Retrieved Lessons
- `apply-single-click-rule`: Resolve targets relative to the clicked cell. Discard out-of-bounds targets without wrapping. Evaluate conditions and compute writes from the original board, then apply them simultaneously to a copy. A flip complements the target's original value; a set writes the specified value. Untargeted bits stay unchanged, and no writes trigger further clicks.
- `state-prediction-p01-h04` and `state-prediction-p01-h08` jointly support a simple `g2/1` working rule: clear the clicked cell and flip its immediate right neighbor if present. H04's G click changed `000001100` to `000001010`: G cleared and H went from 0 to 1. H08's E click changed `000111001` to `000100001`: E cleared and F went from 1 to 0. Neither always setting nor always clearing the right neighbor fits both observations.
- `state-prediction-p01-h03`, `state-prediction-p01-h01`, and `state-prediction-p01-h02` provide `g2/0` examples, not additional tests of `g2/1`. Those examples support setting the clicked cell to 1 with no other observed changes; they do not resolve the `1` branch.

## Execution Checklist
1. Verify that the input contains nine binary digits. Locate the specified button and read its glyph and bit from the original board. For T06, E is at row 2, column 2, and the fifth bit of `011011011` is 1, so select `g2/1`.
2. Compare the query with the evidence for that branch. T06 shares E and an original F value of 1 with H08, but the surrounding board differs. The right-neighbor flip is supported as a working rule, not established for every input.
3. Derive the candidate successor. Under the clear-and-flip rule, E and F both go from 1 to 0 and every other bit stays unchanged, yielding `011000011`. Verify that the candidate has nine bits in `ABCDEFGHI` order and reproduces both recorded transitions when applied to their original boards.
4. Distinguish the candidate from a unique answer. For example, a rule that clears the clicked cell and writes the right neighbor to 0 if an in-bounds left neighbor is 1, and to 1 otherwise, also fits H04 and H08. It would leave F at 1 in T06 because D is 0. Thus the supplied evidence does not uniquely determine T06; `011000011` is the provisional prediction under the simpler flip rule. When evidence does resolve the successor, return the verified nine-bit board.

## Cautions
An unchanged bit may have been assigned its existing value. A clipped target reveals nothing about what would happen in bounds. Do not treat an unobserved branch as a no-op, borrow effects from another branch, or infer a transition from the goal, remaining click budget, or terminal reward. The empty action space calls for prediction only, not an environment action.

Current observations and environment feedback always override this skill.