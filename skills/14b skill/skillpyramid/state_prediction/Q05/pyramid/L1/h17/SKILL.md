---
name: state-prediction-q05-h17
description: |
  Skill for Instance Q05 with color-branch rearrangement delegation
---

# State Prediction for Q05 Instance

## Purpose
Predict queue states after key presses by applying color-specific permutations, delegating branch-type determination to shared logic.

## When to Use
When executing key presses (K1/K2/K3) on Instance Q05 and the inspected color's cards are in a known branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: branch type determined | provides: queue rearrangement based on key and branch]
2. For K1 (B):  
   - BOTH_LEFT: Swap positions 3 ↔ 5  
   - BOTH_RIGHT: (Unobserved)  
   - SPLIT: (Unobserved)  
3. For K2 (R):  
   - BOTH_RIGHT: Swap positions 2 ↔ 4  
   - SPLIT: Swap positions 2 ↔ 5  
   - BOTH_LEFT: (Unobserved)  
4. For K3 (G):  
   - SPLIT: Swap positions 1 ↔ 5 and 3 ↔ 4  
   - BOTH_LEFT/BOTH_RIGHT: (Unobserved)  

## Verification
Confirm queue matches expected state after applying key-specific permutation rules, with branch-type determination validated by shared logic.

## Constraints / Guardrails
- Unobserved branch cases (e.g., K1-BOTH_RIGHT) require additional observation
- Only applies to Instance Q05 with inspection_colors {"K1": "B", "K2": "R", "K3": "G"}
- Delegates branch-type determination to shared color-branch-rearrangement logic

## Output
Queue state after executing key-specific permutation based on observed branch configurations
