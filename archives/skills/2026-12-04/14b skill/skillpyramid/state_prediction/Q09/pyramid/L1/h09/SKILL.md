---
name: state-prediction-q09-h09
description: |
  Provisional Skill for Instance Q09 with shared card-swap operation
---

# Provisional Skill for Instance Q09

## Purpose
Predict card-position changes from K1/K2/K3 presses using a reusable card-swap mechanism based on inspection color distribution

## When to Use
Triggered when the inspection key (K1/K2/K3) is pressed and its assigned color's two cards are in:
- BOTH_LEFT (both in positions 1–3)
- BOTH_RIGHT (both in positions 4–6)
- SPLIT (one in left half, one in right half)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (R/B/G) mapped to the pressed key
- Precise positions of the two cards matching the inspection color

## Workflow
1. **K1 (Red):**  
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: both Red cards in right half | provides: split Red cards across halves]  
   - *Evidence:* Trajectory H09, Step 1: Initial Red cards at positions 4 and 6 → After K1, Red cards at positions 3 and 5.  
   - *Untested Cases:* Effects when Red cards are in the left half or split.  

2. **K2 (Blue):**  
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: both Blue cards in left half | provides: split Blue cards across halves]  
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: Blue cards split | provides: move left Blue card to right half]  
   - *Evidence:* Trajectory H09, Steps 2–3: Both Blue in left → split after K2; split Blue → left Blue moved to right after K2.  
   - *Untested Cases:* Effects when Blue cards are both in the right half.  

3. **K3 (Green):**  
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: both Green cards in left half | provides: split Green cards across halves]  
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: Green cards split | provides: reunite Green cards in left half]  
   - *Evidence:* Trajectory H09, Steps 4–5: Both Green in left → split after K3; split Green → reunited in left after K3.  
   - *Untested Cases:* Effects when Green cards are both in the right half.  

## Verification
Confirm that card positions have been modified according to the referenced swap operation's rules for the detected configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT)

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Does not define specific swap patterns - those are handled by the referenced operation
- Assumes queue maintains six distinct cards throughout the operation
- Untested cases remain unverified and should be treated as unknown

## Output
Modified queue state with cards repositioned according to the inspection color's configuration and the referenced swap operation's rules
