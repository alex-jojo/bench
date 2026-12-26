---
name: state-prediction-q05-h11
description: |
  Applies color-position-rearrangement rules for trajectory H11 with context-specific logic
---

# State Prediction for Trajectory H11

## Purpose
Determines color-position rearrangement rules for trajectory H11 using standardized color-position-rearrangement skill.

## When to Use
- When analyzing trajectory H11
- When the queue contains two cards of the color assigned to K1 (B), K2 (R), or K3 (G)

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- The key press (K1, K2, or K3) and its assigned color (B, R, G)
- The positional state of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. **Identify the key and its color**:
   - K1 → Blue (B)
   - K2 → Red (R)
   - K3 → Green (G)
2. **Determine the positional state** of the two cards:
   - BOTH_LEFT: Both cards in positions 1–3
   - BOTH_RIGHT: Both cards in positions 4–6
   - SPLIT: One card in 1–3, one in 4–6
3. **Delegate to color-position-rearrangement** with the identified color and state:
   ```text
   [reuse skill: color-position-rearrangement | when: color {COLOR} and state {STATE} | provides: standardized position-based rearrangement]
   ```
4. **Cost one action** regardless of queue change

## Verification
- Confirm the color and state match the key's assignment
- Ensure the color-position-rearrangement skill is triggered with correct parameters
- Verify action cost is applied

## Constraints / Guardrails
- Only applies to trajectory H11
- Assumes color-position-rearrangement skill handles the actual rearrangement logic
- Unresolved cases (e.g., K3 in BOTH_LEFT/BOTH_RIGHT) remain untested

## Output
A rearranged queue with the two cards of the specified color moved according to the positional state rules, with one action cost applied
