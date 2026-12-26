---
name: state-prediction-q05-h14
description: |
  Key Press Effects Leveraging Color-Position Rearrangement
---

## Key Press Effects Leveraging Color-Position Rearrangement

### Purpose
Determine the effect of key presses (K1/B, K2/R, K3/G) based on color-position states, using standardized rearrangement rules.

### When to Use
- When analyzing key press outcomes in card rearrangement tasks
- When the color's positional state (BOTH_LEFT, BOTH_RIGHT, SPLIT) affects card movement

### Inputs / Expected Context
- A queue of six distinct cards with IDs
- A key press associated with a color (K1/B, K2/R, K3/G)
- The positional state of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT)

### Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Determine the positional state** of the two cards:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card is in 1–3, the other in 4–6.
3. **Delegate to color-position-rearrangement** for standardized processing:
   ```text
   [reuse skill: color-position-rearrangement | when: color and positional state | provides: position-based rearrangement]
   ```
4. **Record the action cost** (1 action consumed regardless of queue change).

### Verification
- Confirm the positional state of the color cards before and after the action.
- Validate that the rearrangement follows the rules from color-position-rearrangement.
- Ensure the action cost is applied.

### Constraints / Guardrails
- Relies on color-position-rearrangement for consistent rules across all positional states.
- Assumes the shared skill handles edge cases and variations in card IDs.
- Maintains the original action cost behavior (1 action per press).

### Output
A record of the key press effect, including the rearranged queue state and action cost.
