---
name: state-prediction-q10-h14
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q10 with Reuse of Position Case Detection
---

### Skill: Rearrangement Rules for Key Presses in Instance Q10

#### Purpose
Applies key-specific rearrangement rules for K1 (G), K2 (B), and K3 (R) based on detected card position cases (BOTH_LEFT/SPLIT/BOTH_RIGHT).

#### When to Use
- When determining the effect of pressing K1 (G), K2 (B), or K3 (R)
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

#### Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target color for the key (G, B, or R)
- Predefined rules for each key-color combination

#### Workflow
1. **Detect Position Case**: Use [reuse skill: position-case-detection-and-rearrangement | when: detecting card position cases | provides: position case analysis and key-specific rearrangement] to identify the case (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the target color.
2. **Apply Rearrangement**: Follow the deterministic rules defined in the shared skill for the detected case and key.
3. **Update Queue**: Reorder the queue according to the applied rule.

#### Verification
- Confirm the new queue matches expected transformations from recorded examples
- Ensure the same key and case consistently apply the same rule within an instance

#### Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances
- Unresolved cases (e.g., K2 SPLIT) require additional observations
- The same key and case always use the same rule within an instance

#### Output
- Updated queue after applying the key's rearrangement rule for the detected case
