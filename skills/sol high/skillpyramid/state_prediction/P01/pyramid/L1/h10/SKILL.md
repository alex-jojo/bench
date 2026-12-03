---
name: state-prediction-p01-h10
description: |
  Predict one P01 click using the provisional rules supported by trajectory H10.
---

# P01 H10 — Provisional One-Click Prediction

## Purpose
Use H10’s observed transitions to predict a single click without treating untested behavior as established.

## When to Use
Use when predicting a click on the P01 layout from H10 evidence.

## Inputs / Expected Context
- A pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`) and the button clicked.
- P01 glyphs: `g1` at A, H, I; `g2` at E, F, G; `g3` at B, C, D.

## Workflow
Supply the provisional branches below to the one-click executor.

[reuse skill: apply-single-click-rule | when: applying the H10 branches to a P01 board | provides: one-click prediction in ABCDEFGHI order or an undetermined result]

### g1 — A, H, I
**Original clicked bit 0:** Set the clicked cell to 1.  
**Evidence:** H10 step 1, I: `110101000 → 110101001`; step 4, H: `000001001 → 000001011`. Only the clicked cell changed in each case. This rules out unconditional flips at other offsets that were in bounds in either click. Setting and toggling both fit. The original-bit-1 branch and offsets clipped in both observations remain untested.

### g2 — E, F, G
**Original clicked bit 1:** Set the clicked cell to 0.  
**Evidence:** H10 step 5, F: `000001011 → 000000011`. Only F changed; west neighbor E stayed 0 and south neighbor I stayed 1. Unconditional flips at those offsets do not fit, but writes that preserve existing bits or effects under other conditions are not ruled out. Clearing and toggling F both fit. The original-bit-0 branch and offsets off-board at F remain untested.

### g3 — B, C, D
**Original clicked bit 1:** Set the clicked cell and its immediate west neighbor to 0.  
**Evidence:** H10 step 2, D: `110101001 → 110001001`; only D changed, and west was off-board. Step 3, B: `110001001 → 000001001`; B and its west neighbor A both changed from 1 to 0, and nothing else changed. A self-only rule cannot explain B’s recorded transition. Clearing and toggling west both fit because no in-bounds west neighbor starting at 0 was tested. The original-bit-0 branch remains untested.

## Verification
When replaying H10, check each predicted board against its recorded post-click board. H10 earned terminal reward 0 because its final board `000000011` differed from the goal `010000010`; that mismatch does not invalidate any recorded transition.

## Constraints / Guardrails
An unlisted glyph-and-bit branch is undetermined, not a no-op or the inverse of a listed branch. The listed writes are provisional predictions, not proof that other effects are absent on untested boards.

## Output
A predicted nine-bit board in `ABCDEFGHI` order, or `undetermined` when no H10 branch covers the click.
