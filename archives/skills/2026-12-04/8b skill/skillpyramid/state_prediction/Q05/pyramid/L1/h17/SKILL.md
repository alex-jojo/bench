---
name: state-prediction-q05-h17
description: |
  Skill: Color-Specific Position Rearrangement Rules with Reuse
---

# Skill: Color-Specific Position Rearrangement Rules with Reuse

## Purpose
Apply color-position-based rearrangement rules using a shared mechanism while retaining unique contextual handling.

## When to Use
- When a key press (K1/B, K2/R, K3/G) requires position-based rearrangement
- When the two cards of the color are in positions 1–3 (BOTH_LEFT), 4–6 (BOTH_RIGHT), or split (one in each half)

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- A key press associated with a color (K1, K2, or K3)
- The positional state of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Determine the positional state** of the two cards:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card is in 1–3, the other in 4–6.
3. [reuse skill: color-position-rearrangement | when: positional state identified | provides: standardized rearrangement]
4. **Cost one action** regardless of whether the queue changes.

## Verification
- Confirm the positional state of the color cards before and after the action.
- Ensure the rearrangement follows the rule for the identified state.
- Verify the action cost is applied.

## Constraints / Guardrails
- The same key and positional state always use the same rearrangement rule.
- The action costs one action even if the queue remains unchanged.
- This skill assumes consistent behavior across all instances for the same color and positional state.
- Unresolved cases (e.g., ambiguous movement direction in BOTH_RIGHT scenarios) require further evidence for precise rule definition.

## Output
A rearranged queue with the two cards of the specified color moved according to the positional state rules, leveraging the shared mechanism for standardization.
