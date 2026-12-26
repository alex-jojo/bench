---
name: state-prediction-q09-h05
description: |
  Skill for Instance Q09 with K3 Green Split Rearrangement Delegation
---

# Skill for Instance Q09

## Purpose
Apply color-specific rearrangement rules for K1 (Red), K2 (Blue), and K3 (Green) based on card distribution across queue halves, with delegation to atomic operations where applicable.

## When to Use
Triggered during state prediction tasks for Instance Q09 where card colors and their positional distributions match the defined rules.

## Inputs / Expected Context
- Queue with six distinct cards (R, B, G colors, each appearing twice)
- Inspection color assignment (K1: Red, K2: Blue, K3: Green)
- Card distribution state (SPLIT, BOTH_LEFT, BOTH_RIGHT)

## Workflow
### Supported Rules:
- **K1 (Red):**  
  - **SPLIT** (one red in positions 1–3, one in 4–6): Rearrange using source positions **[4, 1, 2, 3, 5, 6]**.  
  *(Observed in step 3 of trajectory H05.)*

- **K2 (Blue):**  
  - **SPLIT** (one blue in positions 1–3, one in 4–6): Rearrange using source positions **[5, 2, 3, 4, 1, 6]**.  
  - **BOTH_RIGHT** (both blues in positions 4–6): Rearrange using source positions **[3, 1, 2, 4, 5, 6]**.  
  *(Observed in steps 2 and 4 of trajectory H05.)*

- **K3 (Green):**  
  - **BOTH_LEFT** (both greens in positions 1–3): Rearrange using source positions **[5, 1, 2, 3, 4, 6]**.  
  *(Observed in step 1 of trajectory H05.)*
  - **SPLIT** (one green in positions 1–3, one in 4–6):  
    [reuse skill: k3-green-split-rearrangement | when: split green cards | provides: move left green to 4 and right to 6]

## Verification
Confirm:
- For K1 SPLIT: Source positions [4, 1, 2, 3, 5, 6] applied correctly.
- For K2 SPLIT: Source positions [5, 2, 3, 4, 1, 6] applied correctly.
- For K2 BOTH_RIGHT: Source positions [3, 1, 2, 4, 5, 6] applied correctly.
- For K3 BOTH_LEFT: Source positions [5, 1, 2, 3, 4, 6] applied correctly.
- For K3 SPLIT: Delegation to `k3-green-split-rearrangement` successfully moves left green to position 4 and right green to position 6.

## Constraints / Guardrails
- Only applicable to Instance Q09 with six distinct cards (R, B, G × 2).
- Rules are derived from trajectory H05 observations; untested cases remain speculative.
- Delegation to `k3-green-split-rearrangement` requires exactly two green cards in SPLIT configuration.

## Output
Queue state with cards rearranged according to the applicable rule for the inspected color and distribution branch.

## Unresolved Cases
- **K1** with **BOTH_LEFT** or **BOTH_RIGHT** (no observed data).  
- **K2** with **BOTH_LEFT** (no observed data).  
- **K3** with **BOTH_RIGHT** (no observed data).  

**Trajectory Evidence:**  
- **H05** confirms the above rules for K1 SPLIT, K2 SPLIT/BOTH_RIGHT, and K3 BOTH_LEFT.  
- **K3 SPLIT** is now resolved via delegation to `k3-green-split-rearrangement`.  
- Other cases remain untested and cannot be ruled out.
