---
name: state-prediction-p01-h11
description: |
  Predict P01 click outcomes from H11 observations while distinguishing working defaults from unresolved branches.
---

# P01 — H11 Provisional Click Rules

## Purpose
Use H11’s before-and-after boards to predict one click without treating a provisional rule as confirmed.

## When to Use
Use when predicting a P01 click with H11 as the evidence base.

## Inputs / Expected Context
A pre-click P01 board in `ABCDEFGHI` order and the clicked button. The glyph groups are g1 (`A`, `H`, `I`), g2 (`E`, `F`, `G`), and g3 (`B`, `C`, `D`).

## Workflow
Use the H11 branch descriptions below as the supplied rule.

[reuse skill: apply-single-click-rule | when: predicting one click from a pre-click P01 board | provides: branch selection and simultaneous application of the supplied rule]

### g1 — A, H, I
**Evidence:** H11 contains no g1 clicks. H changes when G is clicked in step 6, which shows an effect of G, not how H behaves when clicked.

**Predict:** Neither branch is known. Do not assume a no-op or a self-flip.

### g2 — E, F, G
**Evidence:** In step 5, F starts at `1` and only F changes to `0`; its east neighbor is off-board. In step 6, G starts at `1` and changes to `0`, while its immediate east neighbor H changes from `0` to `1`. All other bits stay unchanged in both steps.

**Predict:** For a clicked `1`, provisionally change it to `0`. If the immediate east neighbor starts at `0`, predict that it becomes `1`. Setting and flipping east both fit the evidence but disagree when east starts at `1`, so that case is unresolved. The clicked-`0` branch is untested.

### g3 — B, C, D
**Evidence:** In steps 1 and 3, D and C start at `0`, and only the clicked cell changes to `1`. In steps 2 and 4, C and D start at `1` and change to `0`. C also changes its immediate west neighbor B from `1` to `0`, while D has no west neighbor. The repeated C click in step 3 leaves B at `0`, ruling out flipping west on every C click.

**Predict:** Provisionally flip the clicked bit. For a clicked `1`, predict that a west neighbor starting at `1` becomes `0`. Clearing and flipping west both fit, so a west neighbor starting at `0` is unresolved. For a clicked `0`, use a self-only flip as a working default: the observations do not rule out clearing a west neighbor that starts at `1`.

## Verification
Check the provisional rules against H11’s individual before-and-after boards. H11 earned terminal reward `1` because its final board `001010011` matched the goal. That reward verifies the terminal match, not the individual transition rules.

## Constraints / Guardrails
If the H11 rules do not determine the full successor board, report it as undetermined rather than filling in an untested effect. Label any prediction that uses the g3 clicked-`0` working default as provisional.

## Output
A predicted nine-bit successor board in `ABCDEFGHI` order, or an undetermined result that identifies the unresolved branch or neighbor case.
