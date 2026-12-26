---
name: state-prediction-p01-h07
description: |
  Predict a single P01 click using H07’s provisional rules while keeping untested behavior unresolved.
---

# P01 — H07 Provisional Click Rules

## Purpose
Use the H07 before-and-after boards to make provisional single-click predictions without treating one trajectory as proof of a complete rule.

## When to Use
Use when predicting a P01 click under the H07 hypothesis. H07 supports provisional rules for `g1` clicked at `0` and for `g2` or `g3` clicked at `1`.

## Inputs / Expected Context
- A pre-click board in `ABCDEFGHI` order (`ABC / DEF / GHI`).
- The clicked button and its glyph: `g1` at A, H, I; `g2` at E, F, G; `g3` at B, C, D.

## Workflow
Use the provisional branches below as the supplied rule for one click.

[reuse skill: apply-single-click-rule | when: predicting one P01 click under H07 | provides: glyph-and-original-bit branch selection and simultaneous board updates]

### g1 — A, H, I
- **Provisional `0` branch:** Set the clicked bit to `1`; leave all other bits unchanged.
- **Evidence:** In step 3, clicking `I=0` produced `000000000 → 000000001`. In step 4, clicking `H=0` produced `000000001 → 000000011`. Only the clicked bit rose. In step 4, `I` stayed `1`, ruling out flipping or clearing it in that case, but not setting it to `1`. Other neighbor writes could likewise have been hidden if they assigned bits their existing values.
- **Unresolved:** The `1` branch was not tested, so the evidence does not distinguish setting the clicked bit to `1` from toggling it.

### g2 — E, F, G
- **Provisional `1` branch:** Clear the clicked bit and its immediate right neighbor, if present.
- **Evidence:** In step 1, clicking `G=1` produced `011000110 → 011000000`. Only `G` and its immediate right neighbor `H` fell to `0`. The farther-right `I` stayed `0`, ruling out flipping the entire bottom row in that case, but not clearing it.
- **Unresolved:** Flipping `G` and `H` also fits because both started at `1`. The effect on a right neighbor starting at `0` is unresolved. The `0` branch was not tested.

### g3 — B, C, D
- **Provisional `1` branch:** Clear the clicked bit and its immediate left neighbor, if present.
- **Evidence:** In step 2, clicking `C=1` produced `011000000 → 000000000`. Only `C` and its immediate left neighbor `B` fell to `0`. The farther-left `A` stayed `0`, ruling out flipping the entire top row in that case, but not clearing it.
- **Unresolved:** Flipping `C` and `B` also fits because both started at `1`. The effect on a left neighbor starting at `0` is unresolved. The `0` branch was not tested.

## Verification
Check that the provisional branches reproduce the four recorded before-and-after transitions. H07’s terminal reward of `1` confirms only that the final board matched the goal; the before-and-after boards are the evidence for individual transitions.

## Constraints / Guardrails
Do not borrow rules from other trajectories or infer an untested branch. A prediction made by choosing a provisional rule does not resolve alternatives that also fit H07.

## Output
A provisional nine-bit prediction in `ABCDEFGHI` order for a supplied branch, or an undetermined result when H07 provides no branch for the click.
