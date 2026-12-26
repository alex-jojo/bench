---
name: state-prediction-q05-h03
description: |
  **Skill for Instance Q05** with color-branch-specific queue rearrangement
---

# State Prediction Q05 - H03

## Purpose
Execute key-specific queue rearrangements for K1 (B) and K2 (R) when their respective colors are in a SPLIT configuration, leveraging the color-branch-rearrangement base skill.

## When to Use
- When pressing K1 (B) and both blue cards are split (one in positions 1–3, one in 4–6)
- When pressing K2 (R) and both red cards are split (one in positions 1–3, one in 4–6)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (SPLIT) for the inspected color (B or R)

## Workflow
1. **For K1 (B) - SPLIT**:  
   - [reuse skill: color-branch-rearrangement | when: K1+B+SPLIT | provides: queue rotation]  
   - This triggers the base skill to apply the predefined permutation for K1+B+SPLIT.

2. **For K2 (R) - SPLIT**:  
   - [reuse skill: color-branch-rearrangement | when: K2+R+SPLIT | provides: card swap]  
   - This triggers the base skill to apply the predefined permutation for K2+R+SPLIT.

## Verification
- Confirm that the queue has been rearranged according to the permutation rules defined for the key and branch type in the color-branch-rearrangement base skill.
- Ensure no untested branches (BOTH_LEFT/BOTH_RIGHT) are assumed or applied.

## Constraints / Guardrails
- Only applicable when the inspected color's cards are in a SPLIT configuration.
- Avoid assumptions about untested branch types (BOTH_LEFT/BOTH_RIGHT) for any key.
- Does not handle edge cases where the branch type cannot be determined.

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type, as defined in the color-branch-rearrangement base skill.
