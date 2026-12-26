# Predict a Single Glyph Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board from a nine-bit pre-click state, a clicked button, and evidence for the matching transition rule. Distinguish a uniquely supported successor from a provisional prediction.

## Possible Strategies
Select the rule by glyph and the clicked cell’s original bit. Compare plausible rules against the recorded transitions for that branch. If the surviving rules differ, check whether they actually produce different boards on the current input: clipping or a write that preserves an existing bit can make different rules agree.

## Retrieved Lessons
- `apply-single-click-rule` supplies the update procedure: locate targets relative to the clicked cell, discard off-board targets without wrapping, and evaluate all conditions and writes from the original board. A flip complements the original target bit; a set writes the specified bit. Apply all writes simultaneously, preserve untargeted bits, and do not chain clicks.
- For P01’s `g3/0` branch, the H04 records show D changing `000001001` to `000101001` and C changing `000101001` to `001101001`. H02 shows B changing `101110001` to `111110001`, and H08 shows C changing `000000000` to `001000000`. Only the clicked bit changed in each case, so setting just that bit to `1` is a simple provisional rule. H02 rules out *unconditionally* clearing the immediate left neighbor: A started at `1` and stayed `1` when B was clicked.
- H01 and H03 describe `g3` clicks starting at `1`; those records do not establish the neighbor effects of a `g3` click starting at `0`.

## Execution Checklist
1. Verify that the input has nine binary digits in `ABC / DEF / GHI` order. Check the button’s position, glyph, and original bit against the observation. For P01, `g1` is on A, H, I; `g2` on E, F, G; and `g3` on B, C, D.
2. Compare candidate rules with the full recorded successors for the matching branch. Apply each surviving candidate mentally to a copy of the original board, using the simultaneous update procedure above.
3. For the supplied case, C is `g3` at row 1, column 3 and starts at `0` in `110010000`. Setting only C gives the provisional successor `111010000`. A rule that also clears the immediate left neighbor when the cell directly below exists and starts at `0` fits the same records: the condition was false on the H04 C click and the H02 B click, D had no left neighbor, and B was already `0` on the H08 C click. Here F is `0` and B is `1`, so that alternative gives `101010000`. The supplied evidence therefore does not uniquely determine the successor.
4. Verify that each candidate result is nine bits in `ABCDEFGHI` order and that every untargeted bit is unchanged. Return one board if the supported rules agree; otherwise identify the uncertainty and label any best-effort board as provisional. The empty action space makes this a prediction-only task.

## Cautions
An unchanged bit does not prove there was no write, and a clipped target reveals nothing about what would happen in bounds. An unobserved branch is not a no-op. Use recorded before-and-after boards as transition evidence; the goal, remaining clicks, and terminal reward do not affect the rule.

Current observations and environment feedback always override this skill.