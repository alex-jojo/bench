---
name: state-prediction-r02-h10
description: |
  Provisional Skill for Instance H10 using relationship-based track editing
---

# Provisional Skill for Instance H10

## Purpose
Execute track modifications for button presses using a shared relationship-evaluation mechanism that determines the pre-press connectivity state of the inspection pair and applies button-specific edits.

## When to Use
When processing button presses (K1, K2, or K3) that require modifying tracks based on the connectivity state of their assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press | provides: relationship-based track modification]
2. Apply the resulting track edit to the map state according to the button-specific rules defined in higher-level configuration:
   - For K2 (CD):
     - If relationship is *direct*: Remove track CD
     - If relationship is *indirect*: Remove a connecting track (e.g., AD, CE) to break the indirect path
   - For K1 (AB):
     - If relationship is *indirect*: Add direct track AB
   - For K3 (BE):
     - If relationship is *indirect*: Add track DE (as observed in step 6)

## Verification
- Confirm the inspection pair's pre-press relationship was evaluated correctly using the shared skill
- Verify the track edit matches the button-specific rule for the identified relationship
- Ensure the edit was applied to the correct track as defined by higher-level configuration

## Constraints / Guardrails
- Button-specific edit rules must be explicitly defined in higher-level configuration
- Relationship evaluation must occur before the button press
- Does not handle edge cases where multiple valid edits exist for a relationship

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules defined in higher-level configuration
