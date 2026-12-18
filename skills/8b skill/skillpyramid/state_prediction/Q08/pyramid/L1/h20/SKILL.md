---
name: state-prediction-q08-h20
description: |
  Skill: Key-Specific Rearrangement Rules with Position-Based Logic
---

## Skill: Key-Specific Rearrangement Rules with Position-Based Logic

### Supported Rules
1. **K1 (Green)**:
   - **Split**: Move the rightmost G card to the left half. 
     - Example: In step 7, G25 (position 3) was moved to position 6 (right), while G11 (position 1) remained. This suggests moving the left G card to the right when both are in the left half.
   - **Both in Left**: Move the left G card to the right half.
   - **Both in Right**: No change (observed in step 4).

2. **K2 (Red)**:
   - **Split**: Move both R cards to the right half.
     - Example: In step 3, R51 (position 2) and R99 (position 5) were moved to positions 6 and 4, respectively.
   - **Both in Right**: No change (observed in step 4).

3. **K3 (Blue)**:
   - **Split**: Move the right B card to the left half and the left B card to the right half.
     - Example: In step 1, B89 (position 6) moved to position 1 (left), and B16 (position 3) moved to position 4 (left). This may indicate a shift to align both in the left half.
   - **Both in Left**: Move the left B card to the right half.
     - Example: In step 5, B16 (position 1) moved to position 2 (left), and B89 (position 5) moved to position 6 (right).

### Unresolved Cases
- **K3 (Blue)**: In step 5, the rule appears inconsistent (one B card moves left, one moves right). Further evidence is needed to clarify.
- **K1 (Green)**: In step 2, pressing K1 had no observable effect, suggesting possible ambiguity in split cases.

### Observations
- The trajectory achieves the goal within the budget (reward=1), validating the rules' effectiveness in this context.
- The rules are derived from the observed changes in the queue states, with some cases requiring further verification.

## Workflow
1. [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. Based on the determined case (BOTH_LEFT/BOTH_RIGHT/SPLIT) and key (K1/K2/K3), apply the specific transformation rules:
   - **K1 (Green)**:
     - **Split**: Move the rightmost G card to the left half.
     - **Both in Left**: Move the left G card to the right half.
     - **Both in Right**: No change.
   - **K2 (Red)**:
     - **Split**: Move both R cards to the right half.
     - **Both in Right**: No change.
   - **K3 (Blue)**:
     - **Split**: Move the right B card to the left half and the left B card to the right half.
     - **Both in Left**: Move the left B card to the right half.

## Verification
- Confirm positions of target color cards before and after transformation.
- Validate that transformations follow the defined case rules.
- Ensure the queue length remains 6 cards.

## Constraints / Guardrails
- Requires exactly two cards of the target color.
- Does not modify non-target cards unless specified by higher-level rules.
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves).

## Output
- Modified queue state after applying key-specific transformations.
