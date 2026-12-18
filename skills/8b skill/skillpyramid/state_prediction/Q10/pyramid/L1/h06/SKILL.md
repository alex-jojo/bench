---
name: state-prediction-q10-h06
description: |
  Skill: Applies key-specific rearrangement rules using position case detection
---

## Skill: Applies Key-Specific Rearrangement Rules Using Position Case Detection

### Purpose
Executes color-based rearrangement rules for K3 (Red) and K1 (Green) by leveraging position case detection through a reusable skill.

### When to Use
- When applying K3 (Red) or K1 (Green) rearrangement rules based on card positions
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

### Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K3 for Red, K1 for Green)
- Predefined rules for key-specific transformations

### Workflow
1. [reuse skill: position-case-detection-and-rearrangement | when: detecting position cases | provides: case-specific rearrangement]
2. Update queue according to the applied rule

### Verification
- Confirm transformations match recorded examples (e.g., K3 BOTH_LEFT → positions 6 and 2)
- Ensure consistency within the same key and case

### Constraints / Guardrails
- K2 (Blue) rules are unresolved
- Unresolved cases (e.g., K1 SPLIT) require additional observations
- Rules are consistent within an instance

### Output
- Updated queue after applying key-specific rearrangement for detected case
