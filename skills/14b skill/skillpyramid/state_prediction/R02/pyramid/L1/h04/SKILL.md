---
name: state-prediction-r02-h04
description: |
  **Skill: Button-Specific Track Edit Rules**
---

# Button-Specific Track Edit Rules

## Purpose
Define button-specific rules for modifying tracks based on the pre-press relationship (direct/indirect/disconnected) of the assigned inspection pair, delegating relationship evaluation to a shared skill.

## When to Use
When a button press (K1, K2, or K3) requires applying track modifications based on the connectivity state of its assigned inspection pair (AB, CD, or BE), after relationship evaluation.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- Predefined button/relationship-to-edit mappings (defined in this skill)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press | provides: relationship-based track modification]
2. Apply the following button-specific edit rules based on the inspection pair's pre-press relationship:
   - **K1 (AB):**
     - **Disconnected (AB):** Remove CE
     - **Indirect (AB):** Add AB
     - **Direct (AB):** Add CD
   - **K2 (CD):**
     - **Direct (CD):** Remove CD
     - **Disconnected (CD):** Add BC
     - **Indirect (CD):** Remove AD
   - **K3 (BE):**
     - **Disconnected (BE):** Add BE
     - **Direct (BE):** Remove BE
   - **Unresolved Cases:** K3's effect when BE is indirectly connected (no evidence in H04)

## Verification
- Confirm the shared skill correctly evaluated the inspection pair's relationship.
- Verify the track edit matches the rule for the button and relationship.
- Ensure the edit was applied to the correct track as defined in this skill's rules.

## Constraints / Guardrails
- Edit targets are defined exclusively in this skill's rules.
- Relationship evaluation must be completed before applying these rules.
- Does not handle edge cases where multiple valid edits exist for a relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules defined in this skill.
