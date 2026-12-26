---
name: state-prediction-r02-h01
description: |
  Button Press Effects Based on Inspection Pair Relationships (Delegated)
---

# Button Press Effects Based on Inspection Pair Relationships (Delegated)

## Purpose
Delegate track modification logic to a shared skill that evaluates inspection pair relationships and applies button-specific edits.

## When to Use
When processing button presses (K1, K2, K3) that require track edits based on the pre-press relationship of their assigned inspection pair (AB, CD, BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Determine the relationship between the inspection pair's stations:
   - Direct: A direct track exists between the pair.
   - Indirect: Stations are connected through other stations.
   - Disconnected: No route exists between the pair.
2. [reuse skill: track-edit-based-on-relationship | when: button press requires relationship-based track edit | provides: modified track map with relationship-dependent edit applied]
3. Apply the resulting track modification from the shared skill.

## Verification
- Confirm the relationship was evaluated correctly by the shared skill.
- Verify the track edit matches the rule for the button and relationship defined in the shared skill.
- Ensure the edit was applied to the correct track as determined by the shared skill's rules.

## Constraints / Guardrails
- Button/relationship/edit mappings are defined in the shared skill.
- Relationship evaluation must be done before the button press.
- Unresolved cases (e.g., K1's direct/indirect behavior) require further testing.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules defined in the shared skill.
