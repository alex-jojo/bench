# Predict a Glyph Click Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next nine-bit board after one specified click on P01. Distinguish a result determined by an explicit rule from a provisional prediction based on recorded examples.

## Possible Strategies
Select the rule branch using the clicked button’s glyph and its bit on the original board. Prefer an explicit rule. Otherwise, compare before-and-after records for the same branch, prioritizing examples at the same button. Compare candidate rules by what they would write on the queried board: differences that are clipped or that write an existing bit do not change the prediction.

## Retrieved Lessons
- `apply-single-click-rule` separates branch selection from board updates. Resolve targets relative to the clicked cell, discard out-of-bounds targets without wrapping, and compute every write from the original board before applying them simultaneously. A flip complements the original target bit; a set writes the specified value.
- `state-prediction-p01-h01` and `state-prediction-p01-h02` give direct evidence for `g1` starting at `1` on A: `111100011` → `011100011` and `111011001` → `011011001`. Only A changed in both. Clearing only A is a supported working rule. Setting its east neighbor to `1` also fits these examples and yields the same prediction when B already holds `1`.
- `state-prediction-p01-h04` and `state-prediction-p01-h08` corroborate the self-clear prediction at H and I, respectively, but those positions clip different offsets. The A example in `state-prediction-p01-h03` starts at `0` and does not establish the `1` branch.

## Execution Checklist
1. Verify that the before-state contains nine bits in `ABC / DEF / GHI` order. Check the button against the P01 glyph map: `g1` at A, H, I; `g2` at E, F, G; `g3` at B, C, D. Read the starting bit from the board and check it against any supplied value.
2. Select the matching branch and separate observed changes from inferred writes. If evidence-supported candidates yield different boards and the evidence does not distinguish them, identify the unresolved effect rather than guessing. If they agree, return the common prediction, marked provisional when based only on examples.
3. Evaluate all in-bounds writes against the original board, apply them simultaneously, and preserve every untargeted bit. Do not trigger further clicks.
4. Verify each predicted write and serialize exactly nine bits in `ABCDEFGHI` order. For the supplied case, A starts at `1` on `111011010`; the supported self-clear rule changes only A, giving the provisional successor `011011010`.

## Cautions
Do not assume an unobserved branch is a no-op or mirrors the other starting bit. An unchanged cell may have been written to its existing value, and a clipped target provides no evidence about what would happen in bounds. The goal, remaining clicks, and terminal reward do not determine individual transitions. With no available environment actions, rely on the supplied rules and records rather than probing.

Current observations and environment feedback always override this skill.