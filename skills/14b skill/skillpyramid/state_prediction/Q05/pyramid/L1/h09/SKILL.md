---
name: state-prediction-q05-h09
description: |
  **Skill for Q05:** Apply key-specific queue rearrangement rules for observed branch configurations
---

# Q05 State Prediction (H09)

## Purpose
Predict and execute queue rearrangements for Q05 based on key presses and observed branch patterns, delegating branch identification to the shared color-branch-rearrangement framework.

## When to Use
When executing a key press (K1/K2/K3) and the inspected color's cards are in a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT), with documented patterns for K1/K3 and partial data for K2.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Observed branch type for the inspected color (BOTH_LEFT, BOTH_RIGHT, or SPLIT)

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press and branch type identified | provides: branch type determination]
2. For **K1/K3** with **BOTH_RIGHT** branch (both inspected color cards in positions 4–6):
   - Swap positions 1 and 4 (verified in H09.1 and H09.2)
3. For **K2** with **SPLIT** branch (red cards in positions 3 and 4):
   - Swap green cards in positions 2 and 5 (observed in H09.3)
4. For **K1/K3** with **SPLIT** branch (unconfirmed patterns):
   - Apply inconsistent effects requiring further validation (H09.4)
5. **BOTH_LEFT** scenarios (no observations) remain untested

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, with documented exceptions for unconfirmed patterns. The branch type determination is validated via the color-branch-rearrangement skill.

## Constraints / Guardrails
- SPLIT branch rules for K1/K3 are unconfirmed and require additional validation
- BOTH_LEFT scenarios are untested and may require separate rules
- Only applies to observed configurations in the provided trajectory

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type, with documented limitations for unconfirmed cases
