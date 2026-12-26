---
name: state-prediction-q12-h17
description: |
  Skill: Key-Specific Rearrangement Execution for Q12 (with reuse)
---

# Key-Specific Rearrangement Execution for Q12

## Purpose
Apply key-specific card position modifications after delegating branch type determination and base rearrangement to a shared skill.

## When to Use
When executing K2 (G) or K3 (R) presses with observed branch types (BOTH_LEFT, SPLIT) for their respective colors, after core logic has been processed.

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K2 or K3) with associated inspection color (G or R)
- Precomputed branch type (BOTH_LEFT, SPLIT) from card-position-rearrangement

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with branch type | provides: card position modification]
2. For K3 (R) with BOTH_RIGHT branch: Confirm rightmost R card moves to front (as observed in step 5).
3. For K2 (G): 
   - If SPLIT, ensure right G card moves to position 3 (observed in steps 2 and 4).
   - If BOTH_LEFT with adjacent G cards, confirm they move to front (observed in final step).
4. Note: K1 (B) rules remain unresolved due to insufficient data.

## Verification
- Confirm K3 (R) moves rightmost R to front when BOTH_RIGHT.
- Confirm K2 (G) applies right G to position 3 for SPLIT and front-moves adjacent Gs for BOTH_LEFT.
- Note unresolved K1 (B) cases remain unverified.

## Constraints / Guardrails
- Only applies to K2 (G) and K3 (R) with observed branch patterns.
- K1 (B) cases remain unverified and unsupported.
- Assumes exactly two cards of the inspected color exist in the queue.

## Output
A modified queue state with key-specific adjustments applied after core rearrangement logic from card-position-rearrangement.
