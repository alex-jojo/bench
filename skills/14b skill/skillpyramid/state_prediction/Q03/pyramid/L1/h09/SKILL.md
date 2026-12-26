---
name: state-prediction-q03-h09
description: |
  Skill for Instance Q03 with color-branch permutation delegation
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue based on color branch determination and tested scenarios for this instance.

## When to Use
When executing key presses (K1, K2, K3) on Instance Q03's queue configuration, specifically for the tested permutation scenarios documented in trajectory H09.

## Inputs / Expected Context
- Current queue state (six distinct cards with colors R, B, G, each appearing twice)
- Selected key press (K1, K2, K3)
- Precomputed permutation rules for this instance's tested scenarios

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before applying permutation | provides: branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT)]
2. For K1 (G) - BOTH_LEFT:
   - When branch is BOTH_LEFT, move the first B card to front and last B card to end
   - Example: `["R12","G96","G95","R35","B68","B46"]` → `["B68","R12","G96","G95","R35","B46"]`
3. For K3 (B) - SPLIT:
   - When branch is SPLIT, move both B cards to end with swapped positions
   - Example: `["B68","R12","G96","G95","R35","B46"]` → `["R12","G96","G95","R35","B46","B68"]`
4. For K2 (R) - BOTH_LEFT:
   - When branch is BOTH_LEFT, move last B card to front and first B card to second position
   - Example: `["R12","R35","G95","G96","B46","B68"]` → `["B68","R12","R35","G95","G96","B46"]`

## Verification
- Confirm branch classification matches queue state via reused inspection skill
- Validate permutation matches documented examples for tested scenarios
- Ensure untested branch scenarios are explicitly marked as unresolved

## Constraints / Guardrails
- Permutation rules only validated for tested scenarios (K1-BOTH_LEFT, K3-SPLIT, K2-BOTH_LEFT)
- Unresolved cases (other branches for K1/K2/K3) require additional testing
- Branch determination delegated to inspect-color-determine-branch-for-permutation skill

## Output
- Modified queue state following key-specific permutation rules for tested scenarios
