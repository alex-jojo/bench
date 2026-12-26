---
name: state-prediction-p01-h15
description: |
  Predict single-click transitions on P01 from H15’s provisional rules and flag cases the trace does not resolve.
---

# P01 H15 Provisional Click Rules

## Purpose
Use H15’s observations to predict the result of one click without treating untested behavior as established.

## When to Use
Use when predicting a click on P01 from H15 evidence or checking a prediction against a recorded H15 transition.

## Inputs / Expected Context
- The pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button. A, H, and I have glyph `g1`; E, F, and G have glyph `g2`; B, C, and D have glyph `g3`.

## Workflow
Supply the pre-click board, clicked button, and provisional rules below to the executor. If the applicable rule does not determine the full board, report the result as undetermined.

[reuse skill: apply-single-click-rule | when: evaluating one P01 click with H15’s provisional rules | provides: glyph-and-original-bit branch selection and simultaneous boundary-clipped updates]

- **g1 — A, H, I:** Provisionally flip only the clicked bit. A changed `1→0` in steps 1 and 8. H changed `0→1` in step 3 and `1→0` in step 6. No other cell changed on any of these clicks. This rules out a mandatory in-bounds neighbor flip in those cases, but not an effect conditioned on an untested board pattern.
- **g2 — E, F, G:** Provisionally flip the clicked bit. On a `1` click, also predict `0→1` for an in-bounds east neighbor that was `0`. In step 2, E changed `1→0` and F changed `0→1`, ruling out a self-only rule for that click. At the right edge, only F changed: `1→0` in step 5 and `0→1` in step 7. These edge clicks do not establish what a `0` click does when an east neighbor exists. For a `1` click with an east neighbor already at `1`, the trace cannot distinguish flipping the neighbor from setting it to `1`.
- **g3 — B, C, D:** On a `1` click, provisionally clear the clicked bit and predict `0→1` for an in-bounds west neighbor that was `0`. In step 4, B changed `1→0` and A changed `0→1`, ruling out a self-only rule for that click. Flipping the west bit and setting it to `1` both fit. No `0` click, west neighbor already at `1`, or clipped west target was observed. Use the executor’s clipping convention for an off-board west target, but flag that prediction as untested.

## Verification
When replaying an H15 step, compare the complete before/after differences, not just the clicked bit. H15 ended at `000101101`, not the goal `011110001`, and earned terminal reward `0`. That does not invalidate any recorded transition.

## Constraints / Guardrails
Do not treat an unresolved neighbor effect as a no-op or borrow a rule from another glyph or bit branch. Neither the goal nor the remaining click count selects the transition rule.

## Output
A provisional nine-bit board in `ABCDEFGHI` order, or an undetermined result identifying the unresolved case.
