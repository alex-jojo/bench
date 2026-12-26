# Predict a Glyph-and-Bit Board Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board after one specified button selection. Return the successor in `ABCDEFGHI` order when the applicable rule determines it. If the evidence permits different successors, identify what remains undetermined and label any working prediction as provisional.

## Possible Strategies
Use the button’s glyph and its bit on the original board to select the rule branch. If the branch is not supplied explicitly, compare recorded before-and-after boards for that same glyph and bit. Prefer a simple rule that reproduces all matching observations, but check whether clipping or writes that leave a bit unchanged could conceal effects that matter on the current board.

## Retrieved Lessons
- **Apply one branch to the original board.** Resolve targets by their row and column offsets from the selected cell. Discard off-board targets without wrapping. A flip complements the original target bit; a set writes a specified value. Evaluate every condition and write from the original board, then apply the changes simultaneously. Preserve untargeted cells and do not trigger additional clicks.
- **Combine the matching P01 observations.** For `g2` starting at `1`, H04 records G taking `000001100` to `000001010`: G clears and its right neighbor H goes from `0` to `1`. H08 records E taking `000111001` to `000100001`: E clears and its right neighbor F goes from `1` to `0`. Together they support a working rule that clears the selected cell and flips its immediate right neighbor if present. Neither a fixed right-neighbor value nor a self-only rule fits both observations.
- **Keep evidence branch-specific.** The `g2` observations starting at `0` in H01, H02, and H03 do not determine what happens when the selected bit is `1`. A missing observation is not evidence of a no-op.

## Execution Checklist
1. Validate the nine-bit input and read it as `ABC / DEF / GHI`. Confirm the selected cell’s position, glyph, and original bit against the current observation. In P01, `g1` is on A, H, I; `g2` is on E, F, G; and `g3` is on B, C, D.
2. Check the matching rule against the available full-board transitions, not just the bits that visibly changed. Check whether any evidence-compatible alternatives would change the successor for this input.
3. For P01 T08, `001 / 110 / 110` places E at `1` and F at `0`. The working `g2` rule clears E and flips F to `1`, giving the provisional successor `001101110`. The exact result is not uniquely determined by the supplied evidence: an additional write clearing the cell immediately below would have been clipped in H04 and invisible in H08, where H was already `0`. It would clear H here and instead yield `001101100`.
4. Verify that the prediction has nine bits in `ABCDEFGHI` order, that all in-bounds writes match the chosen branch evaluated on the original board, and that untargeted bits are unchanged. If the branch is missing or plausible alternatives disagree, state the uncertainty rather than presenting an exact result as established.

## Cautions
An unchanged bit does not prove it was untargeted. A boundary observation cannot test a clipped effect. Do not borrow a rule from another glyph or the opposite original bit. The goal, remaining click budget, and terminal reward do not determine the transition. With an empty action space, this task is prediction only.

Current observations and environment feedback always override this skill.