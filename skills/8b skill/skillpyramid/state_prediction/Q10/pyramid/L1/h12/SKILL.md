---
name: state-prediction-q10-h12
description: |
  Skill that delegates card position case detection and rearrangement to a shared skill for K1, K2, or K3 actions
---

## Skill: Rearrangement Rules for Keys K1, K2, K3

### Purpose
Delegates card position case detection and rearrangement to a shared skill for K1 (G), K2 (B), and K3 (R) actions.

### When to Use
- When executing actions for K1, K2, or K3 in the card queue
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

### Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) and its associated color (G, B, or R)

### Workflow
[reuse skill: position-case-detection-and-rearrangement | when: pressing K1, K2, or K3 | provides: position case detection and rearrangement]

### Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

### Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

### Output
- Updated queue after applying the key's rearrangement rule for the detected case
