---
name: state-prediction-q10-h03
description: |
  Skill: Applies Position-Case-Based Rearrangement Rules using shared detection logic
---

# Skill: Applies Position-Case-Based Rearrangement Rules

## Purpose
Executes key-specific rearrangement actions based on detected card position cases (BOTH_LEFT/SPLIT/BOTH_RIGHT) for K1 (G), K2 (B), and K3 (R) by reusing shared detection logic.

## When to Use
- When applying K1, K2, or K3 actions in trajectory H03
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3)
- Predefined rules for position-case transformations (contained in position-case-detection-and-rearrangement)

## Workflow
1. **Detect Position Case**: Identify whether the key's color cards are BOTH_LEFT, SPLIT, or BOTH_RIGHT.
2. [reuse skill: position-case-detection-and-rearrangement | when: detected case | provides: key-specific rearrangement]
3. **Update Queue**: Apply the transformation rule for the key and case to reorder the queue.

## Verification
- Confirm the new queue matches expected transformations from recorded examples (e.g., K2 BOTH_LEFT → B94 to position 5)
- Ensure consistent application of rules within the same instance

## Constraints / Guardrails
- Relies on the shared position-case detection skill for rule application
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- Rules are consistent within an instance but may vary between instances

## Output
- Updated queue after applying the key's rearrangement rule for the detected case
