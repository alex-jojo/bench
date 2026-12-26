---
name: state-prediction-q07-h20
description: |
  Provisional Skill for Instance Q07 with color-position reuse
---

# Provisional Skill for Instance Q07

## Purpose
Apply key-specific color-based positional rearrangement rules using a reusable detection mechanism.

## When to Use
Before any key press action when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
[reuse skill: color-positional-rearrangement | when: detecting card distribution | provides: case identification]
1. Use the `color-positional-rearrangement` skill to identify the spatial distribution of the inspected color's cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
2. Apply key-specific rearrangement based on the detected case:
   - **K1 (B - Blue):**  
     - **BOTH_LEFT**: Swap positions 1 and 4  
       - *Evidence*: Step 2 (trajectory H20) swapped B62 (pos1) with G62 (pos4).
     - **BOTH_RIGHT**: Swap positions 2 and 4  
       - *Evidence*: Step 4 (trajectory H20) had inconsistent results, suggesting potential dependency on additional factors.
     - **SPLIT**: Swap positions 1 and 6  
       - *Evidence*: Step 5 (trajectory H20) moved G66 (pos1) to pos6 and G62 (pos2) to pos1.
   - **K3 (G - Green):**  
     - **BOTH_RIGHT**: Swap positions 4 and 6 (or rotate 4–5–6)  
       - *Evidence*: Step 1 (trajectory H20) moved R10 (pos4) to pos6, G62 (pos5) to pos4, G66 (pos6) to pos5.  
     - **SPLIT**: Swap positions 3 and 6  
       - *Evidence*: Step 3 (trajectory H20) swapped R25 (pos3) with R10 (pos6).  
     - **BOTH_LEFT**: Swap positions 1 and 6  
       - *Evidence*: Step 5 (trajectory H20) moved G66 (pos1) to pos6 and G62 (pos2) to pos1.
   - **K2 (R - Red):**  
     - **SPLIT**: Swap positions 1 and 2  
       - *Evidence*: Step 4 (trajectory H20) swapped G66 (pos1) with G62 (pos2).  
     - **BOTH_LEFT** and **BOTH_RIGHT** are **untested**.

## Verification
- Confirm case identification via `color-positional-rearrangement` reuse
- Validate key-specific swap execution matches historical evidence

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue
- Avoid assumptions about untested cases (K2 with BOTH_LEFT/BOTH_RIGHT)
- Do not apply rules for untested configurations

## Output
A queue state modified according to the key-specific rearrangement rule for the inspected color
