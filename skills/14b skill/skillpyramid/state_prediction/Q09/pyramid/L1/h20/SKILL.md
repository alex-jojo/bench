---
name: state-prediction-q09-h20
description: |
  Skill for Instance Q09 with K3 split rule reuse
---

# K3 Green Split Rearrangement Integration

## Purpose
Execute color-specific rearrangement rules for K1 (Red), K2 (Blue), and K3 (Green) based on card distribution patterns in the queue.

## When to Use
Triggered when:
- A key (K1, K2, or K3) is pressed
- The queue contains six distinct cards with two cards of the inspected color

## Inputs / Expected Context
- Queue with six distinct cards (positions 1–6)
- Inspection color assigned to K1 (Red), K2 (Blue), or K3 (Green)
- Card distribution pattern (SPLIT, BOTH_LEFT, BOTH_RIGHT) for the inspected color

## Workflow
1. **For K1 (Red):**  
   - If red cards are **SPLIT**, [reuse skill: k3-green-split-rearrangement | when: SPLIT | provides: green-card-rearrangement]  
   - *Unresolved cases:* No defined behavior for BOTH_LEFT or BOTH_RIGHT

2. **For K2 (Blue):**  
   - If blue cards are **BOTH_RIGHT**, rotate the first three positions left by two steps (e.g., [A,B,C] → [C,A,B])  
   - *Unresolved cases:* No defined behavior for SPLIT or BOTH_LEFT

3. **For K3 (Green):**  
   - If green cards are **SPLIT**, [reuse skill: k3-green-split-rearrangement | when: SPLIT | provides: green-card-rearrangement]  
   - *Unresolved cases:* No defined behavior for BOTH_LEFT or BOTH_RIGHT

## Verification
Confirm that:
- For K1 (Red):  
  - If SPLIT, the red cards are in positions 1–3 and 4–6 (no action required for K1 in this skill)
- For K2 (Blue):  
  - If BOTH_RIGHT, first three positions are rotated left by two steps
- For K3 (Green):  
  - If SPLIT, the left green card is in position 4 and the right green card is in position 6 (via reuse of k3-green-split-rearrangement)

## Constraints / Guardrails
- Only applies to the specific rules documented in this skill
- Unresolved cases remain undefined and should not be assumed
- Requires exactly two cards of the inspected color in the queue

## Output
Queue state modified according to the executed rule for the pressed key
