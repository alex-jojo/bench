---
name: state-prediction-r02-h06
description: |
  Provisional Skill for Button Actions (with relationship-based track edit delegation)
---

### Provisional Skill for Button Actions

**Supported Rules:**

- **K1 (AB):**
  - When **A-B** are **indirectly connected**, **add AB**.
  - When **A-B** are **directly connected**, **add DE**.
  - *Evidence*: Trajectory H06, steps 1 (added AB) and 4 (added DE).

- **K2 (CD):**
  - When **C-D** are **directly connected**, **remove CD**.
  - When **C-D** are **indirectly connected** (e.g., via A), **remove AD**.
  - *Evidence*: Trajectory H06, steps 2 (removed CD) and 3 (removed AD).

- **K3 (BE):**
  - When **B-E** are **indirectly connected** (e.g., via C), **add DE**.
  - *Evidence*: Trajectory H06, step 5 (added DE).

**Unresolved Cases:**
- No evidence for K1 when **A-B** are **disconnected** (no route exists).
- No evidence for K2 when **C-D** are **disconnected**.
- No evidence for K3 when **B-E** are **directly connected** or **disconnected**.

[reuse skill: track-edit-based-on-relationship | when: button press requires relationship-based track edit | provides: relationship evaluation and track modification]

**Observations from H06:**
- K1 toggles tracks based on A-B connectivity, but the target (AB or DE) depends on the relationship.
- K2 removes CD or AD based on C-D connectivity.
- K3 adds DE when B-E are indirectly connected, but the target (DE) is unrelated to BE. This suggests a possible dependency on other stations (e.g., E's connections).

**Conclusion:**
The skill prioritizes actions based on the inspection pair's relationship (direct/indirect) and applies specific edits. However, untested scenarios (e.g., disconnected pairs, different edit targets for K3) require further data to confirm.

## Purpose
Execute button-specific track modifications based on pre-press relationship evaluation of assigned inspection pairs (AB, CD, BE).

## When to Use
When a button press (K1, K2, or K3) requires modifying tracks based on the pre-press relationship of its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- Predefined rules mapping button/relationship to track edits (defined in this skill)

## Workflow
1. Determine the relationship between the inspection pair's stations using graph traversal:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: Stations are connected through other stations.
   - **Disconnected**: No route exists between the pair.
2. Trigger the [reuse skill: track-edit-based-on-relationship] with:
   - The pressed button (K1, K2, or K3)
   - The inspection pair (AB, CD, or BE)
   - The predefined rules from this skill for the button/relationship
3. Apply the resulting track modification (add/remove) as specified by the shared skill.

## Verification
- Confirm the relationship was evaluated correctly using graph traversal.
- Verify the track edit matches the rule for the button and relationship.
- Ensure the edit was applied to the correct track as defined in this skill's rules.

## Constraints / Guardrails
- Edit targets depend on the button and relationship (defined in this skill).
- Relationship evaluation must be done before the button press.
- Does not handle edge cases where multiple valid edits exist for a relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules defined in this skill.
