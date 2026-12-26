---
name: state-prediction-q09-h06
description: |
  **Provisional Skill:** Apply color-specific swap rules using a shared repositioning mechanism
---

# State Prediction for Q09-H06

## Purpose
Execute color-specific card swaps in the queue using a reusable repositioning operation, with rules tailored to K1/K2/K3 inspection colors

## When to Use
Triggered during Q09 instance when pressing K1 (R), K2 (B), or K3 (G) and their assigned color cards are in:
- BOTH_LEFT (positions 1–3)
- BOTH_RIGHT (positions 4–6)
- SPLIT (one in left half, one in right half)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapped to pressed key (K1: R, K2: B, K3: G)
- Precise positions of the two cards matching the inspection color

## Workflow
1. [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection key pressed | provides: card repositioning based on color configuration]
2. Apply Q09-specific rules for post-repositioning state prediction:
   - For K3 (G): After swap, verify G cards' new positions match observed transitions (e.g., G50 moved from pos 4 to 1)
   - For K1 (R): Confirm R cards follow split/grouped patterns from H06 trajectory
   - For K2 (B): Validate B card movements align with documented swaps

## Verification
Confirm queue state matches expected transitions from H06 trajectory, with card positions modified according to the shared repositioning operation and Q09-specific rules

## Constraints / Guardrails
- Only applicable for Q09 instance with documented color-specific rules
- Requires exact two-card-per-color constraint (enforced by shared skill)
- Unresolved cases (e.g., untested K3 split scenarios) require additional validation

## Output
Queue state with cards repositioned according to inspection color configuration and Q09-specific rules, matching observed H06 transitions
