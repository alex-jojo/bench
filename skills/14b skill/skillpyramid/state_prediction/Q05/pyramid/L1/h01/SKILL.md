---
name: state-prediction-q05-h01
description: |
  Skill for Instance Q05 with color-branch rearrangement reuse
---

# State Prediction for Q05 Instance

## Purpose
Execute key-specific queue rearrangements for instance Q05 by delegating to the color-branch-rearrangement base skill.

## When to Use
When performing a key press (K1/K2/K3) and the inspected color's cards are in a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. Identify the positions of both cards for the inspected color in the current queue
2. Determine the branch type (BOTH_LEFT if both cards in positions 1-3, BOTH_RIGHT if both in 4-6, SPLIT if one in each half)
3. [reuse skill: color-branch-rearrangement | when: key press and branch type identified | provides: queue rearrangement based on key and branch]

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards.

## Constraints / Guardrails
- No evidence for K1 when both B cards are in the left half (BOTH_LEFT)
- K3's SPLIT rule is based on one step; further testing needed to confirm consistency
- Only applicable when exactly two cards of the inspected color exist in the queue

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type

### Supported Rules:
- **K1 (B):**
  - **BOTH_RIGHT**: Swap positions 1 ↔ 4 (Trajectory H01 Step 4).
  - **SPLIT**: Move left B to position 6 and right B to position 4 (Trajectory H01 Step 5).

- **K2 (R):**
  - **BOTH_RIGHT**: Swap positions 2 ↔ 4 (Trajectory H01 Step 1).

- **K3 (G):**
  - **BOTH_RIGHT**: Swap positions 1 ↔ 4 (Trajectory H01 Step 2).
  - **SPLIT**: Move right G to position 1 and left G to position 2 (Trajectory H01 Step 3).
  - **BOTH_LEFT**: Move the second G (position 2) to position 6 (Trajectory H01 Step 6).
