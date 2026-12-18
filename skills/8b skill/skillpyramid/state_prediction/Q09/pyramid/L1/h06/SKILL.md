---
name: state-prediction-q09-h06
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with position-based framework reuse
---

## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (Red)**:
  - **Split**: Move both cards to the left half (as per position-based-rearrangement framework).
  - **Untested**: Behavior for `BOTH_LEFT` or `BOTH_RIGHT` cases.

- **K2 (Blue)**:
  - **BOTH_LEFT**: Move one card to the right half (as per position-based-rearrangement framework).
  - **BOTH_RIGHT**: No change (as per position-based-rearrangement framework).
  - **Untested**: Behavior for `SPLIT` cases.

- **K3 (Green)**:
  - **BOTH_RIGHT**: Move one card to the left half (as per position-based-rearrangement framework).
  - **Untested**: Behavior for `BOTH_LEFT` or `SPLIT` cases.

### Observations
- **K1**'s split rule reliably moves both cards to the left, as seen in Step 2. However, Step 4 shows no change when pressing K1 in a split state, suggesting possible exceptions or untested scenarios.
- **K2**'s `BOTH_LEFT` rule successfully moves a card to the right (Step 7), but its `BOTH_RIGHT` rule appears inert (Step 3).
- **K3**'s `BOTH_RIGHT` rule consistently moves one card left (Step 1), but no other cases are tested.

### Unresolved Cases
- **K1**: Behavior for `BOTH_LEFT` or `BOTH_RIGHT` is untested.
- **K2**: Behavior for `SPLIT` cases is untested.
- **K3**: Behavior for `BOTH_LEFT` or `SPLIT` cases is untested.

### Evidence
- **Trajectory H06** (ID: H06) demonstrates the rules for `K1` (split → left), `K2` (BOTH_LEFT → right), and `K3` (BOTH_RIGHT → left). The terminal reward confirms the goal was achieved within the budget.

## Workflow
1. [reuse skill: position-based-rearrangement | when: identifying card position cases | provides: split/both-left/both-right detection]
2. Apply color-specific movement rules:
   - **K1 (Red)**: For split cases, move both cards to the left half.
   - **K2 (Blue)**: For BOTH_LEFT, move one card to the right half; for BOTH_RIGHT, leave unchanged.
   - **K3 (Green)**: For BOTH_RIGHT, move one card to the left half.
3. Execute position swaps according to specific color rules.

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to position-based rules and color-specific logic for the identified case.
