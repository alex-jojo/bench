---
name: state-prediction-q05-h12
description: |
  Skill for Instance Q05 with color-branch rearrangement delegation
---

# Instance Q05 with Color-Branch Rearrangement

## Purpose
Execute key-specific queue permutations for Q05 instance using color-branch rearrangement rules

## When to Use
When processing key presses (K1/K2/K3) for Q05 instance and needing to rearrange the queue based on inspected color and branch configuration

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press executed | provides: queue rearrangement based on color and branch]

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards

## Constraints / Guardrails
- Specific permutation rules are defined in the color-branch-rearrangement base skill
- Unresolved cases remain untested (K1/SPLIT, K2/SPLIT, and edge cases for K3/BOTH_RIGHT)
- Only applicable when exactly two cards of the inspected color exist in the queue

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type

## Observed Rules
- **K1 (B):** When both B cards are in positions 1–3 (BOTH_LEFT), swap positions 3 and 5.  
  *(Observed in step 2 of H12: [B63, B49, G55, G72, R50, R85] → [B63, B49, R50, G72, G55, R85].)*

- **K2 (R):** When both R cards are in positions 4–6 (BOTH_RIGHT), swap positions 2 and 4.  
  *(Observed in step 1 of H12: [B63, G72, G55, B49, R50, R85] → [B63, B49, G55, G72, R50, R85].)*

- **K3 (G):**  
  - **BOTH_RIGHT (positions 4–6):** Swap positions 1 and 4.  
    *(Observed in step 3 of H12: [B63, B49, R50, G72, G55, R85] → [G72, B49, R50, B63, G55, R85].)*  
  - **SPLIT (one G in 1–3, one in 4–6):** Rotate positions 1–5 left by 1 (position 1 ← 5, 2 ← 1, 3 ← 2, 4 ← 3, 5 ← 4).  
    *(Observed in step 4 of H12: [G72, B49, R50, B63, G55, R85] → [G55, G72, B49, R50, B63, R85].)*  
  - **BOTH_LEFT (positions 1–3):** Rotate positions 2–6 left by 1 (position 2 ← 6, 3 ← 2, 4 ← 3, 5 ← 4, 6 ← 5).  
    *(Observed in step 5 of H12: [G55, G72, B49, R50, B63, R85] → [G55, B49, R50, B63, R85, G72].)*

## Unresolved Cases
- No evidence for K1/SPLIT or K2/SPLIT branches.  
- No evidence for K3/BOTH_RIGHT when G cards are in positions 4–6 but not both in 4–6 (e.g., one in position 3 and one in 4).  

## Note
These rules are provisional and derived from trajectory H12. Unobserved branches remain untested.
