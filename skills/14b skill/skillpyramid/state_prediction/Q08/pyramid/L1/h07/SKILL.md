---
name: state-prediction-q08-h07
description: |
  Provisional Skill for Instance Q08 with atomic inspection delegation
---

# Provisional Skill for Instance Q08  

## Purpose
Use key presses to move target color cards to designated halves when they are split, leveraging atomic inspection for configuration detection.

## When to Use
Use when green (K1), red (K2), or blue (K3) cards are in a *SPLIT* configuration (one in left half, one in right half) and need to be moved to specific halves.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Configuration detection via [reuse skill: color-position-inspection-and-action | when: target color cards are SPLIT | provides: move both cards to designated half]

## Workflow
1. Use [reuse skill: color-position-inspection-and-action | when: target color cards are SPLIT | provides: move both cards to designated half] to inspect card positions and determine configuration.
2. If target color cards are *SPLIT*:
   - Press **K1** to move both green cards to the left half (positions 1–3).
   - Press **K3** to move both blue cards to the right half (positions 4–6).
   - Press **K2** to move both red cards to the right half (positions 4–6).
3. If target color cards are in *BOTH_LEFT* or *BOTH_RIGHT*, behavior is unconfirmed and requires further testing.

## Verification
- Confirm that the reuse skill correctly identifies *SPLIT* configurations.
- Verify that key presses align with observed outcomes for *SPLIT* cases (e.g., K1 moves green cards to left half).
- Note unresolved behavior when cards are in the same half.

## Constraints / Guardrails
- Only applies to *SPLIT* configurations; same-half behavior is unconfirmed.
- Does not handle edge cases where same-half behavior might vary (e.g., K3 with blue cards in right half).
- Terminal reward of 0 does not invalidate intermediate *SPLIT* rule applications.

## Output
- Key press action (K1, K3, or K2) that moves target color cards to designated halves when they are *SPLIT*.
