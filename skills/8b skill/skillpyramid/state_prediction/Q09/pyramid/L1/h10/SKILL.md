---
name: state-prediction-q09-h10
description: |
  Skill: Apply color-specific card movement rules using position-based case detection
---

### Skill: Apply Color-Specific Card Movement Rules Using Position-Based Case Detection

#### Purpose
Execute color-specific card rearrangement rules for keys K1 (Red), K2 (Blue), and K3 (Green) based on position-based case detection.

#### When to Use
When executing rearrangement actions for keys K1 (Red), K2 (Blue), or K3 (Green) based on card position cases.

#### Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Key identifier (K1, K2, or K3)
- Card color (R, B, or G)
- Case type (split, both-left, both-right)

#### Workflow
1. Identify card positions relative to halves:
   - Split: One card in positions 1–3, one in 4–6
   - Both-left: Both cards in positions 1–3
   - Both-right: Both cards in positions 4–6
2. [reuse skill: position-based-rearrangement | when: case type identified | provides: position-based movement rules]
3. Execute color-specific movement rules based on the key (K1, K2, K3) and case type.

#### Verification
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

#### Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

#### Output
Rearranged queue with cards moved according to position-based rules for the identified case and color-specific logic.
