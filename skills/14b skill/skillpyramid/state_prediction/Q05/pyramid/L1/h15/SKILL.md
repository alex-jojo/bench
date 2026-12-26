---
name: state-prediction-q05-h15
description: |
  Skill for Instance Q05 with color-branch rearrangement reuse
---

# State Prediction for Q05 Instance

## Purpose
Predict queue state transitions for Instance Q05 using key-specific rearrangement rules for confirmed color-branch configurations.

## When to Use
When executing a key press (K1/K2/K3) and the inspected color's cards are in a confirmed branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
[reuse skill: color-branch-rearrangement | when: key press and branch type determined | provides: queue rearrangement based on key and branch]
- Apply the specific permutation rules defined in this skill for the confirmed key-branch combinations:
  - **K1 (B) with BOTH_RIGHT**: Move right-half first card to front, then left half, then remaining right half
  - **K3 (G) with SPLIT**: Move right G card to front
  - **K3 (G) with BOTH_LEFT**: Swap right G card to position 2 and move former position 2 to end

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key-branch combination, matching the example trajectories in H15.

## Constraints / Guardrails
- Only applicable for confirmed key-branch combinations listed in Supported Rules
- Does not handle unresolved cases (K1 with BOTH_LEFT/SPLIT, K2 with any branch, K3 with BOTH_RIGHT)
- Permutation details must be explicitly defined in this skill's Supported Rules

## Output
A rearranged queue state following the key-specific permutation rules for confirmed branch configurations
