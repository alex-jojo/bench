---
name: state-prediction-q10-h11
description: |
  Skill using shared position-case detection logic for K1/G, K2/B, K3/R rearrangement rules
---

# State Prediction Q10 H11

## Purpose
Applies position-case detection and key-specific rearrangement rules for K1 (G), K2 (B), and K3 (R) using the shared position-case-detection-and-rearrangement skill.

## When to Use
- When executing key presses for K1, K2, or K3 in state-prediction-q10 tasks
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) and its associated color (G, B, or R)
- Predefined rules for position-case detection and rearrangement

## Workflow
1. **Detect Position Case**: Use the shared skill to identify whether the target color's cards are in BOTH_LEFT, SPLIT, or BOTH_RIGHT positions.
2. **Trigger Rearrangement**: Apply the key-specific rearrangement rules from the shared skill based on the detected case and key.
3. **Update Queue**: Reorder the queue according to the shared skill's transformation logic.

## Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

## Output
- Updated queue after applying the key's rearrangement rule for the detected case

[reuse skill: position-case-detection-and-rearrangement | when: detecting G SPLIT | provides: green card movement logic]
[reuse skill: position-case-detection-and-rearrangement | when: detecting B SPLIT | provides: blue card movement logic]
[reuse skill: position-case-detection-and-rearrangement | when: detecting R BOTH_RIGHT | provides: red card movement logic]
