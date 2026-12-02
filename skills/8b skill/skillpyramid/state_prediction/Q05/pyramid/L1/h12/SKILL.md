---
name: state-prediction-q05-h12
description: |
  Applies color-position-based rearrangement using standardized rules from color-position-rearrangement
---

# State Prediction Q05-H12

## Purpose
Predicts card rearrangement outcomes by delegating positional state analysis to standardized rules.

## When to Use
- When pressing a key (K1, K2, K3) with an associated color (B, R, G)
- When the queue contains two cards of the key's color in identifiable positional states (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- A key press (K1, K2, or K3) mapping to a color (B, R, G)
- The positional state of the two cards of the key's color

## Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Determine the positional state** of the two cards:
   - BOTH_LEFT: Both cards in positions 1–3
   - BOTH_RIGHT: Both cards in positions 4–6
   - SPLIT: One card in 1–3, one in 4–6
3. **Trigger the standardized rearrangement rule**:
   ```text
   [reuse skill: color-position-rearrangement | when: color and positional state identified | provides: standardized position-based color rearrangement]
   ```
4. **Cost one action** regardless of queue change

## Verification
- Confirm the positional state of the color cards before and after the action
- Ensure the rearrangement follows the rule for the identified state
- Verify the action cost is applied

## Constraints / Guardrails
- Relies on consistent behavior from color-position-rearrangement for same color/state pairs
- Action cost is mandatory even if queue remains unchanged
- Assumes valid positional state identification

## Output
A rearranged queue with the two cards of the specified color moved according to the positional state rules
