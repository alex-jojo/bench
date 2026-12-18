---
name: state-prediction-q10-h07
description: |
  Skill: Applies position case detection and key-specific rearrangement rules for K1 (G), K2 (B), K3 (R) using shared logic
---

### Skill: Applied Rearrangement Rules for Keys K1, K2, K3

#### **Purpose**
Determines the effect of pressing K1 (G), K2 (B), or K3 (R) by detecting card position cases (BOTH_LEFT/SPLIT/BOTH_RIGHT) and applying key-specific transformations via shared logic.

#### **When to Use**
- When predicting queue changes from pressing K1, K2, or K3
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

#### **Inputs / Expected Context**
- Current queue of six cards with distinct IDs
- Target color for the key (G, B, or R)
- Predefined rules for each key-color combination

#### **Workflow**
1. **Detect Position Case and Apply Rule**: [reuse skill: position-case-detection-and-rearrangement | when: position case detection | provides: case classification and transformation logic]

#### **Verification**
- Confirm the new queue matches expected transformations from recorded examples
- Ensure consistency with the shared skill's rules for the same key and case

#### **Constraints / Guardrails**
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

#### **Output**
- Updated queue after applying the key's rearrangement rule for the detected case
