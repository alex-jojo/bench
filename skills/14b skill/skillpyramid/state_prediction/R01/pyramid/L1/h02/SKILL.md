---
name: state-prediction-r01-h02
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationship (Revised)
---

# Button Action Rules Based on Inspection Pair Relationship (Revised)

## Purpose
Determine track modifications based on the inspection pair's pre-press relationship state using a reusable toggle logic.

## When to Use
When a button press is triggered and the inspection pair's relationship needs to be modified according to predefined rules.

## Inputs / Expected Context
- Current map state with all existing tracks
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair (AB, CD, or BE) based on the button pressed.
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair
   - Indirect: No direct track, but connected via other stations
   - Disconnected: No route exists between the pair
3. [reuse skill: track-toggle-based-on-relationship | when: button press | provides: modify track based on relationship state]

## Verification
- For direct relationships: Confirm the track between the pair is removed (via track-toggle-based-on-relationship).
- For disconnected relationships: Confirm the track between the pair is added (via track-toggle-based-on-relationship).
- For indirect relationships: Delegate to the indirect-path-modification skill for validation (via track-toggle-based-on-relationship).

## Constraints / Guardrails
- This skill relies on the track-toggle-based-on-relationship skill for core logic.
- Indirect relationship handling is delegated to the indirect-path-modification skill.
- Track addition/removal applies only to the inspection pair's direct connection, not auxiliary tracks.

## Output
A modified map state with the track between the inspection pair either added (disconnected) or removed (direct), preserving all other tracks unchanged.
