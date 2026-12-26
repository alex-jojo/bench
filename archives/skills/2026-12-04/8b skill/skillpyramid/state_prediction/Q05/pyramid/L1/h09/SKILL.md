---
name: state-prediction-q05-h09
description: |
  Applies color-position rearrangement rules with context-specific trajectory handling
---

## Skill: Color-Based Rearrangement Rules for Key Presses with Reuse

### Supported Rules
- **K1 (Blue)**, **K2 (Red)**, and **K3 (Green)** trigger standardized color-position rearrangement based on the positional state of their cards (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

### Unresolved Cases
- **K2 (Red) SPLIT**:  
  The observed effect in trajectory H09 does not align with direct manipulation of Red cards. It may involve secondary effects (e.g., swapping non-target cards) or unrecorded rules. Further evidence is required to confirm the exact behavior.  

[reuse skill: color-position-rearrangement | when: K1/B, K2/R, K3/G | provides: position-based color rearrangement]

## Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Determine the positional state** of the two cards:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card is in 1–3, the other in 4–6.
3. **Trigger the color-position-rearrangement skill** using the identified color and positional state.
4. **Cost one action** regardless of whether the queue changes.

## Verification
- Confirm the positional state of the color cards before and after the action.
- Ensure the rearrangement follows the rule for the identified state.
- Verify the action cost is applied.

## Constraints / Guardrails
- The same key and positional state always use the same rearrangement rule.
- The action costs one action even if the queue remains unchanged.
- This skill assumes consistent behavior across all instances for the same color and positional state.
