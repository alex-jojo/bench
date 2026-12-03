---
name: state-prediction-p01-h20
description: |
  Predict P01 click transitions using H20’s provisional rules, while keeping untested behavior unresolved.
---

# P01 H20 — Provisional Click Transitions

## Purpose
Use the H20 before/after boards to make one-click predictions without treating a rule that fits the observations as proven.

## When to Use
Use for a P01 click when H20 is the source of transition evidence. H20 supplies a provisional baseline for clicks starting on `0`; it does not resolve clicks starting on `1`.

## Inputs / Expected Context
- The pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button and its glyph: `g1` at A, H, I; `g2` at E, F, G; `g3` at B, C, D.

## Workflow
Supply the same provisional branch for each glyph when the clicked bit starts at `0`: write `1` to the clicked cell and specify no neighbor updates. Supply no branch for a click starting at `1`.

[reuse skill: apply-single-click-rule | when: applying the H20 baseline to a P01 click | provides: branch selection from the pre-click board and simultaneous rule application]

## Verification
Check that the baseline reproduces the recorded transitions. Use the unchanged cells to distinguish what the evidence rules out from what it leaves possible.

- **g1:** H: `101111000 → 101111010`; I: `101111010 → 101111011`. Only the clicked bit changed. The north neighbors E and F stayed `1`, ruling out an unconditional north flip but not a write of `1`. Both clicks were on the bottom row, so neither tested a southward effect in bounds. Applying the baseline at A or to other neighbor configurations is an extrapolation.
- **g2:** E: `101101000 → 101111000`. Only E changed. All eight neighbors were in bounds and unchanged, ruling out an unconditional flip of any of them for this branch. Conditional effects remain possible; for example, a westward write of `1` would have been invisible because D was already `1`. F and G were not clicked, so boundary placements remain untested for g2.
- **g3:** B: `101111011 → 111111011`. Only B changed. Its south neighbor E stayed `1`, ruling out an unconditional south flip but not a write of `1`. A northward effect would have been clipped at B, and neither C nor D was clicked.

## Constraints / Guardrails
No recorded click started on `1`, so the observations cannot distinguish toggling the clicked cell from setting it to `1`. Do not assume either behavior for that branch, or treat the self-only baseline as proven on new boards. H20’s terminal reward of `1` confirms only that the final board matched the goal; the before/after boards supply the transition evidence.

## Output
A provisional nine-bit board in `ABCDEFGHI` order for a click starting on `0`, or an undetermined result for a click starting on `1`.
