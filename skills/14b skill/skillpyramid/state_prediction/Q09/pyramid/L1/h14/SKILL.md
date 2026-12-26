---
name: state-prediction-q09-h14
description: |
  Skill for Instance Q09 with K3 split rearrangement reuse
---

# Skill for Instance Q09

## Purpose
Execute color-specific rearrangement rules for K1 (Red), K2 (Blue), and K3 (Green) based on card positions and inspection triggers.

## When to Use
Triggered during state prediction for Instance Q09 when a color inspection key (K1, K2, K3) detects its target color in specific queue configurations.

## Inputs / Expected Context
- Queue with six distinct cards (R, B, G colors, each appearing twice)
- Inspection color assigned to K1, K2, or K3
- Card positions 1–6 (front to back)

## Workflow
1. **K1 (R) - BOTH_RIGHT**:  
   When both R cards are in positions 4–6, rotate the first three positions right and the last three left.  
   - Evidence: Steps 2 and 6 of trajectory H14.  
   - Example: [G94, B72, G5, R22, B39, R63] → [B72, G5, R22, B39, R63, G94].

2. **K2 (B) - SPLIT**:  
   When one B card is in positions 1–3 and the other in 4–6, move the left B card to position 6.  
   - Evidence: Steps 3 and 5 of trajectory H14.  
   - Example: [B72, G5, R22, B39, R63, G94] → [R63, G5, R22, B39, B72, G94].

3. **K3 (G) - SPLIT**:  
   [reuse skill: k3-green-split-rearrangement | when: green cards split across halves | provides: move left green to position 4 and right green to position 6]

## Verification
Confirm:
- For K1 (R) - BOTH_RIGHT: First three positions rotated right, last three rotated left.
- For K2 (B) - SPLIT: Left B card moved to position 6.
- For K3 (G) - SPLIT: Left green card in position 4, right green card in position 6 (via reuse).

## Constraints / Guardrails
- Only applicable when inspection color matches the key's target color.
- Only applies to observed branches (e.g., K3 - SPLIT).
- Does not alter card positions outside specified rules.

## Output
Queue state transformed according to the triggered color-specific rearrangement rule.
