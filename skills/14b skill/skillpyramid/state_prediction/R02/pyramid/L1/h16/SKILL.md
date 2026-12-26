---
name: state-prediction-r02-h16
description: |
  Provisional Skill for Trajectory H16 with Reused Track Edit Logic
---

### Provisional Skill for Trajectory H16

**Supported Rules:**
- **K3 (BE):**  
  [reuse skill: track-edit-based-on-relationship | when: BE inspection pair | provides: apply relationship-based track edit]
- **K2 (CD):**  
  [reuse skill: track-edit-based-on-relationship | when: CD inspection pair | provides: apply relationship-based track edit]
- **K1 (AB):**  
  [reuse skill: track-edit-based-on-relationship | when: AB inspection pair | provides: apply relationship-based track edit]

**Unresolved Cases:**
- The effect of **K1** when AB is direct or indirectly connected (e.g., A–B via other stations) is untested.
- The effect of **K2** when CD is indirect or disconnected is untested.
- The effect of **K3** when BE is directly connected (track BE exists) is untested.

**Evidence:**
- Trajectory H16 (Steps 1–4) confirms the above rules with observed edits.  
- No conflicting evidence is present in this trajectory.  

**Note:** These rules apply only to the observed states and relationships. Further testing is required to confirm generalizability.

## Purpose
Execute trajectory-specific track modifications for H16 by delegating relationship-based edits to a shared atomic capability.

## When to Use
For trajectory H16, when a button press (K1, K2, or K3) requires modifying tracks based on the pre-press relationship of its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- Predefined rules mapping button/relationship to track edits (defined in this skill)

## Workflow
1. **Pre-Press Evaluation:**  
   - Determine the relationship between the inspection pair's stations (direct/indirect/disconnected) using graph traversal.
2. **Rule Lookup:**  
   - For the pressed button, consult this skill's predefined rules to determine the required track edit (add/remove) based on the relationship.
3. **Delegation:**  
   - [reuse skill: track-edit-based-on-relationship | when: <button-specific inspection pair> | provides: apply relationship-based track edit]
4. **Post-Edit Verification:**  
   - Confirm the track map reflects the edit as per the rule.

## Verification
- Confirm relationship evaluation matches the pre-press state.
- Verify the edit matches the rule for the button and relationship.
- Ensure the edit was applied to the correct track as defined in this skill's rules.

## Constraints / Guardrails
- Edit rules are hard-coded in this skill for K1, K2, K3.
- Relationship evaluation must precede the button press.
- Does not handle edge cases with multiple valid edits for a relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules defined in this skill.
