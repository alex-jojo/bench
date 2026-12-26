---
name: state-prediction-p01-h03
description: |
  Predict P01 click transitions using provisional glyph rules inferred from trajectory H03.
---

# P01 H03 Provisional State Prediction

## Purpose
Use H03’s recorded transitions to predict a single click while distinguishing the working rules from untested behavior and alternative explanations.

## When to Use
Use for P01 when predicting a click from H03 evidence alone.

## Inputs / Expected Context
A nine-bit pre-click board in `ABC / DEF / GHI` order and the clicked button. The P01 glyph groups are `g1` at A, H, I; `g2` at E, F, G; and `g3` at B, C, D.

## Workflow
Supply the H03 working rules below to the executor. Treat any untested branch as undetermined.

[reuse skill: apply-single-click-rule | when: predicting one P01 click from the H03 working rules | provides: resulting board in ABCDEFGHI order or an undetermined result]

### g1 — A, H, I
**Working rule:** On a `0` click, set only the clicked cell to `1`. A `1` click is untested.

**Evidence:** H03 step 2: clicking A at `0` changed `011001000` → `111001000`. Only A changed. B stayed `1` and D stayed `0`, ruling out a mandatory flip of either neighbor in this observation. The corner example does not rule out effects in clipped directions or writes that preserve a neighbor’s value.

### g2 — E, F, G
**Working rule:** On a `0` click, set only the clicked cell to `1`. A `1` click is untested.

**Evidence:** H03 step 4: clicking E at `0` changed `100001000` → `100011000`. Only E changed. E is central, so no immediate neighbor was clipped. Every neighbor retained its bit, ruling out a mandatory flip of any immediate neighbor in this observation, but not a conditional effect or a write that preserves its value.

### g3 — B, C, D
**Working rule:** On a `1` click, clear the clicked cell and its immediate left neighbor, if present. A `0` click is untested.

**Evidence:** H03 step 1: clicking D at `1` changed `011101000` → `011001000`. Only D cleared; its left neighbor was out of bounds. H03 step 3: clicking C at `1` changed `111001000` → `100001000`. Both C and its immediate left neighbor B cleared. F, directly below C, stayed `1`, ruling out a mandatory flip or clear below C in that observation.

**Unresolved alternatives:** Flipping the left neighbor instead of clearing it also fits because the only observed in-bounds left neighbor started at `1`. Also clearing the right neighbor fits both observations: D’s right neighbor was already `0`, and C’s was out of bounds.

## Verification
Check that the working rules reproduce all four recorded transitions. A match confirms consistency with H03, not that the working rules are unique.

## Constraints / Guardrails
The goal and remaining click budget do not affect transitions. H03’s terminal reward `0` means only that the final board `100011000` did not match the goal `100001001`. There was no intermediate reward, and all four recorded transitions remain evidence.

## Output
A provisional nine-bit successor in `ABCDEFGHI` order for a covered branch, or an undetermined result for an untested branch.
