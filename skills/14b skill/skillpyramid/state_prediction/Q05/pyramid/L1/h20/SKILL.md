---
name: state-prediction-q05-h20
description: |
  Skill for Instance Q05 with color-branch rearrangement reuse
---

# Instance Q05 with Color-Branch Rearrangement

## Purpose
Execute key-specific queue rearrangements using the color-branch-rearrangement base skill for inspected colors (B/R/G) and branch types (SPLIT/BOTH_LEFT/BOTH_RIGHT)

## When to Use
When performing a key press (K1/K2/K3) and the inspected color's cards are in a specific branch configuration (SPLIT, BOTH_LEFT, or BOTH_RIGHT)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press with identified branch type | provides: queue rearrangement]
2. Apply the specific permutation rules defined in the color-branch-rearrangement base skill for the current key and branch type
3. Confirm queue state matches the expected rearrangement pattern for the key and branch type

## Verification
Validate that the queue has been rearranged according to the key-specific permutation rules defined in the color-branch-rearrangement base skill, without modifying other cards

## Constraints / Guardrails
- Unresolved cases (e.g., K1 with BOTH_LEFT or K2/K3 with untested branch types) require additional testing beyond the base skill's scope
- Only applicable when exactly two cards of the inspected color exist in the queue
- Does not handle edge cases where branch type cannot be determined

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type, as defined in the color-branch-rearrangement base skill
