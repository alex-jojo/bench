---
name: state-prediction-q09-h08
description: |
  **Skill: Key Press Rearrangement Rules for Instance Q09**
---

# Key Press Rearrangement Rules for Instance Q09

## Purpose
Define specific rearrangement rules for key presses (K1, K2, K3) based on card positions and color inspection patterns, delegating atomic operations where applicable.

## When to Use
Triggered during queue manipulation tasks involving color-specific card rearrangements for keys K1 (R), K2 (B), and K3 (G).

## Inputs / Expected Context
- A queue of six distinct cards with positions 1–6 (front to back)
- Inspection color assigned to K1, K2, or K3
- Card positions categorized as BOTH_LEFT (1–3), BOTH_RIGHT (4–6), or SPLIT (one in each half)

## Workflow
- **K2 (B inspection)**  
  - **BOTH_LEFT**: Rotate left half right by 1, right half left by 1.  
  - **SPLIT**: Swap left B (pos 1) with right B (pos 6), shifting middle cards.  
  - **BOTH_RIGHT**: Rotate right half left by 1.  

- **K3 (G inspection)**  
  - **BOTH_LEFT**: Move first non-G card to position 6.  
  - **SPLIT**: [reuse skill: k3-green-split-rearrangement | when: split green cards | provides: move left green to 4 and right green to 6]  

- **K1 (R inspection)**  
  - **BOTH_RIGHT**: Rotate left half left by 1, right half right by 1.  
  - **SPLIT**: Move left R to front, right R to middle.  

## Verification
Confirm card positions match expected rearrangement patterns for each key-color branch. Validate no unintended side effects beyond target card movements.

## Constraints / Guardrails
- Rules apply only to the specific key-color and branch configuration
- Assumes exactly two cards of the inspected color exist in the queue
- Does not account for edge cases with duplicate colors or missing cards

## Output
A modified queue state reflecting the rearrangement rule applied for the given key and branch
