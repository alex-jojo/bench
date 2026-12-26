---
name: state-prediction-q05-h04
description: |
  Color-Specific Card Swapping with Positional Context (reusing color-position-rearrangement)
---

### Provisional Skill: Color-Specific Card Swapping with Positional Context

**Supported Rules:**
1. **Key Press Effect:** [reuse skill: color-position-rearrangement | when: K1/B, K2/R, or K3/G key press | provides: position-based color rearrangement]
   - This skill delegates to the standardized color-position-rearrangement mechanism for all color swaps.

**Applicability:**
- **K1 (Blue):** Swaps Blue cards using the shared positional rules (BOTH_LEFT → BOTH_RIGHT, etc.).
- **K2 (Red):** Swaps Red cards with the same positional logic.
- **K3 (Green):** Swaps Green cards following the shared rearrangement pattern.

**Unresolved Cases:**
- **Split Case Mechanics:** The exact rearrangement for split positions remains context-dependent (e.g., K3 split → BOTH_LEFT in the trajectory), but the shared skill handles the core positional logic.

## Workflow
1. Detect a key press (K1/B, K2/R, K3/G) and determine the positional state of the color's two cards (BOTH_LEFT, BOTH_RIGHT, SPLIT).
2. [reuse skill: color-position-rearrangement | when: positional state identified | provides: standardized rearrangement]
3. Cost one action regardless of queue changes.

## Verification
- Confirm the positional state before and after the action.
- Ensure the rearrangement follows the shared rules for the identified state.
- Verify the action cost is applied.

## Constraints / Guardrails
- The same key and positional state always use the same rearrangement rule (per shared skill).
- Action costs one action even if the queue remains unchanged.
- This skill assumes consistent behavior across all instances for the same color and positional state.

## Output
A rearranged queue with the two cards of the specified color moved according to the positional state rules (via the shared mechanism).
